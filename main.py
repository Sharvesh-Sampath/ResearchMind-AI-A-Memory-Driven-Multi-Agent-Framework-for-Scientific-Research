from __future__ import annotations

import os
import re
import ast
import json
import logging
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd
import faiss
import torch
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sentence_transformers import SentenceTransformer
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

# ---------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent
DATASET_CANDIDATES = [
    BASE_DIR / "research_dataset" / "arXiv_scientific_dataset.csv",
    BASE_DIR / "arXiv_scientific_dataset.csv",
    BASE_DIR / "data" / "arXiv_scientific_dataset.csv",
]
CACHE_DIR = BASE_DIR / "cache"
OUTPUT_DIR = BASE_DIR / "generated_papers"
CACHE_DIR.mkdir(exist_ok=True)
OUTPUT_DIR.mkdir(exist_ok=True)

EMBEDDING_MODEL_NAME = os.getenv(
    "EMBEDDING_MODEL",
    "sentence-transformers/all-MiniLM-L6-v2",
)
TOP_K_DEFAULT = 10
TOP_K_MAX = 15
ENCODE_BATCH_SIZE = int(os.getenv("ENCODE_BATCH_SIZE", "64"))
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"

PAPER_TITLE = (
    "Mamba-Based Early Detection of Cybersecurity Threats "
    "Using Network Traffic Analysis"
)
SECTIONS = [
    "Abstract",
    "Introduction",
    "Literature Survey",
    "Research Gap and Problem Statement",
    "Objectives",
    "Proposed Methodology",
    "Evaluation Plan",
    "Expected Contributions",
    "Conclusion",
    "References",
]

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("research-paper-generator")

app = FastAPI(
    title="AI Research Paper Generator API",
    description=(
        "Local research-paper drafting API using arXiv dataset retrieval "
        "and editable section-by-section drafts."
    ),
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8501", "http://127.0.0.1:8501"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class GenerateRequest(BaseModel):
    topic: str = Field(min_length=5, max_length=500)
    top_k: int = Field(default=TOP_K_DEFAULT, ge=1, le=TOP_K_MAX)


class ApproveRequest(BaseModel):
    section: str
    content: str = Field(min_length=1, max_length=100000)


class ExportRequest(BaseModel):
    format: str = Field(default="md", pattern="^(md|docx)$")


# ---------------------------------------------------------------------
# Dataset and retrieval index
# ---------------------------------------------------------------------
def find_dataset() -> Path:
    env_path = os.getenv("ARXIV_DATASET_PATH")
    if env_path:
        candidate = Path(env_path).expanduser()
        if candidate.is_file():
            return candidate
        raise FileNotFoundError(
            f"ARXIV_DATASET_PATH is set but the file does not exist: {candidate}"
        )

    for candidate in DATASET_CANDIDATES:
        if candidate.is_file():
            return candidate

    searched = "\n".join(str(p) for p in DATASET_CANDIDATES)
    raise FileNotFoundError(
        "Could not find arXiv_scientific_dataset.csv. Put it in "
        "'research_dataset/arXiv_scientific_dataset.csv' or the project "
        "root, or set ARXIV_DATASET_PATH.\nSearched:\n" + searched
    )


def parse_authors(value: Any) -> str:
    if value is None or (isinstance(value, float) and np.isnan(value)):
        return ""
    if isinstance(value, list):
        return ", ".join(str(x).strip() for x in value if str(x).strip())
    if isinstance(value, str):
        raw = value.strip()
        try:
            parsed = ast.literal_eval(raw)
            if isinstance(parsed, list):
                return ", ".join(str(x).strip() for x in parsed if str(x).strip())
        except (ValueError, SyntaxError):
            pass
        return raw
    return str(value)


def safe_text(value: Any) -> str:
    if value is None or (isinstance(value, float) and np.isnan(value)):
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()


class RetrievalStore:
    def __init__(self) -> None:
        self.df: pd.DataFrame | None = None
        self.model: SentenceTransformer | None = None
        self.index: faiss.Index | None = None
        self.device = DEVICE
        self.dataset_path: Path | None = None

    def load(self) -> None:
        dataset_path = find_dataset()
        logger.info("Loading dataset: %s", dataset_path)
        df = pd.read_csv(dataset_path, low_memory=False)

        required = {"title", "summary"}
        missing = required.difference(df.columns)
        if missing:
            raise ValueError(
                f"Dataset is missing required columns: {sorted(missing)}. "
                f"Found columns: {list(df.columns)}"
            )

        # Preserve source metadata while making expected fields available.
        for column in ("id", "authors", "published_date"):
            if column not in df.columns:
                df[column] = ""

        df = df.fillna("")
        df["title"] = df["title"].astype(str)
        df["summary"] = df["summary"].astype(str)
        df = df.reset_index(drop=True)

        self.dataset_path = dataset_path
        self.df = df
        self.model = SentenceTransformer(
            EMBEDDING_MODEL_NAME,
            device=self.device,
        )

        index_path = CACHE_DIR / "arxiv_minilm.faiss"
        metadata_path = CACHE_DIR / "arxiv_metadata.parquet"
        model_tag_path = CACHE_DIR / "embedding_model.txt"
        expected_tag = EMBEDDING_MODEL_NAME

        # Reuse the cached index only when metadata row count and model match.
        cache_valid = (
            index_path.is_file()
            and metadata_path.is_file()
            and model_tag_path.is_file()
            and model_tag_path.read_text(encoding="utf-8").strip() == expected_tag
        )

        if cache_valid:
            try:
                cached_df = pd.read_parquet(metadata_path)
                cached_index = faiss.read_index(str(index_path))
                if len(cached_df) == len(df) and cached_index.ntotal == len(df):
                    self.df = cached_df
                    self.index = cached_index
                    logger.info("Loaded cached FAISS index with %s records", cached_index.ntotal)
                    return
            except Exception as exc:
                logger.warning("Could not reuse cache; rebuilding it: %s", exc)

        texts = (
            self.df["title"].fillna("").astype(str)
            + ". "
            + self.df["summary"].fillna("").astype(str)
        ).tolist()

        logger.info(
            "Building embeddings for %s records on %s; batch size=%s",
            len(texts), self.device, ENCODE_BATCH_SIZE,
        )
        embeddings = self.model.encode(
            texts,
            batch_size=ENCODE_BATCH_SIZE,
            show_progress_bar=True,
            convert_to_numpy=True,
            normalize_embeddings=True,
        ).astype("float32")

        self.index = faiss.IndexFlatIP(embeddings.shape[1])
        self.index.add(embeddings)
        faiss.write_index(self.index, str(index_path))
        self.df.to_parquet(metadata_path, index=False)
        model_tag_path.write_text(expected_tag, encoding="utf-8")
        logger.info(
            "Index ready: %s records, dimension=%s",
            self.index.ntotal, embeddings.shape[1],
        )

    def retrieve(self, topic: str, top_k: int = TOP_K_DEFAULT) -> list[dict[str, Any]]:
        if self.model is None or self.index is None or self.df is None:
            raise RuntimeError("Retrieval index is not ready.")
        query_vector = self.model.encode(
            [topic],
            convert_to_numpy=True,
            normalize_embeddings=True,
        ).astype("float32")
        k = min(top_k, int(self.index.ntotal))
        scores, ids = self.index.search(query_vector, k)
        results: list[dict[str, Any]] = []

        for score, row_id in zip(scores[0], ids[0]):
            if row_id < 0:
                continue
            row = self.df.iloc[int(row_id)]
            results.append({
                "id": safe_text(row.get("id", "")),
                "title": safe_text(row.get("title", "")),
                "authors": parse_authors(row.get("authors", "")),
                "date": safe_text(row.get("published_date", "")),
                "summary": safe_text(row.get("summary", "")),
                "score": round(float(score), 4),
            })
        return results


store = RetrievalStore()
paper_state: dict[str, Any] = {
    "topic": "",
    "sections": {},
    "papers": [],
}


# ---------------------------------------------------------------------
# Topic-specific paper sections. These are structured draft templates,
# not output from a generative LLM and not experimental findings.
# ---------------------------------------------------------------------
def make_sections(topic: str, papers: list[dict[str, Any]]) -> dict[str, str]:
    topic_clean = topic.strip()
    topic_lower = topic_clean.lower()

    study_lines = []
    reference_lines = []
    for i, paper in enumerate(papers, 1):
        summary = paper["summary"] or "No abstract/summary was available in the dataset."
        study_lines.append(
            f"[{i}] **{paper['title']}**. {summary} "
            f"(Dataset record ID: {paper['id'] or 'not supplied'})."
        )
        author_text = paper["authors"] or "Author details unavailable"
        date_text = f", {paper['date']}" if paper["date"] else ""
        id_text = f", arXiv record {paper['id']}" if paper["id"] else ""
        reference_lines.append(
            f"[{i}] {author_text}, “{paper['title']}”{date_text}{id_text}. "
            "Verify the original publication metadata before submission."
        )

    if not study_lines:
        study_lines = [
            "No relevant records were returned. The literature survey and references "
            "must be completed from verified original publications."
        ]
    if not reference_lines:
        reference_lines = [
            "No references were retrieved. Add and verify original academic sources."
        ]

    abstract = (
        f"This study investigates {topic_clean}. It examines the research problem, "
        "reviews relevant academic work, and identifies issues that should guide "
        "the design of a reproducible methodology. The retrieved records provide "
        "candidate literature for further examination; their metadata and claims "
        "must be checked against the original publications. The proposed study "
        "will define suitable data, preprocessing procedures, analytical or "
        "computational methods, and evaluation criteria. No experimental results "
        "or performance improvements are claimed in this draft. The intended "
        "contribution is an evidence-grounded research framework that can be "
        "validated through future experiments."
    )

    introduction = (
        f"{topic_clean} is the central research problem considered in this study. "
        "A systematic investigation requires a clear definition of the problem, "
        "its practical significance, and the limitations of existing approaches. "
        "Relevant research provides the basis for understanding established "
        "methods, available datasets, evaluation practices, and unresolved "
        "questions.\n\n"
        f"This paper investigates {topic_lower} by retrieving candidate studies "
        "from the supplied arXiv dataset. The retrieved records are intended as "
        "starting points for a literature review, not as automatically verified "
        "evidence. The study structure proceeds from literature analysis and "
        "research-gap validation to objectives, methodology, and an evaluation "
        "plan. Claims about effectiveness must be supported by original sources "
        "and reproducible experiments."
    )

    literature = (
        f"## Literature Survey\n\n"
        "The following candidate records were retrieved by semantic similarity "
        "between the topic and each dataset title/summary. Similarity scores do "
        "not establish publication quality, correctness, or direct relevance. "
        "Review the original papers before using their claims as evidence.\n\n"
        + "\n\n".join(study_lines)
    )

    research_gap = (
        f"The research gap for {topic_lower} must be established by comparing "
        "the methods, datasets, assumptions, and limitations reported in the "
        "original studies. Candidate dimensions for examination include data "
        "coverage, generalisation, reproducibility, computational requirements, "
        "and the suitability of evaluation metrics. These are review questions, "
        "not confirmed gaps until the source papers have been checked.\n\n"
        f"The problem addressed by this draft is how to investigate {topic_lower} "
        "using a clearly specified and reproducible research methodology."
    )

    objectives = (
        f"The primary objective is to investigate {topic_lower} through a "
        "structured review and evidence-based evaluation.\n\n"
        "Specific objectives:\n"
        "1. Identify and review relevant academic studies.\n"
        "2. Compare prior methods, datasets, evaluation metrics, and limitations.\n"
        "3. Validate a research gap from the original literature.\n"
        "4. Define a methodology suitable for the research problem.\n"
        "5. Select appropriate baselines and evaluation measures.\n"
        "6. Conduct reproducible experiments when data and implementation are available."
    )

    methodology = (
        f"The proposed methodology for {topic_lower} consists of the following stages.\n\n"
        "1. Literature review: inspect retrieved candidate records and verify each "
        "relevant claim against the original publication.\n\n"
        "2. Data selection: identify suitable datasets, document provenance and "
        "labels, and inspect data quality and class distribution.\n\n"
        "3. Preprocessing: define missing-value handling, duplicate removal, "
        "feature representation, and data-splitting procedures.\n\n"
        "4. Method development: implement the selected analytical or computational "
        "approach and establish comparable baselines.\n\n"
        "5. Evaluation: define metrics before experiments, record configuration "
        "and resource requirements, and report results only after execution."
    )

    evaluation = (
        f"The evaluation plan for {topic_lower} should define research questions, "
        "datasets, baselines, and success criteria before experiments begin. "
        "The data split must avoid leakage and reflect the intended use case. "
        "Metrics must match the task; for classification, precision, recall, "
        "F1-score, false-positive rate, and a confusion matrix may be suitable. "
        "Where relevant, evaluate latency, computational cost, robustness, and "
        "generalisation. Numerical results must be inserted only after the "
        "experiments have actually been conducted."
    )

    contributions = (
        f"The expected contributions of a study on {topic_lower} are:\n\n"
        "1. A structured synthesis of relevant existing research.\n"
        "2. A clearly defined research problem and evidence-supported gap.\n"
        "3. A documented methodology and data-preparation workflow.\n"
        "4. A reproducible evaluation protocol with justified metrics.\n"
        "5. An analysis of limitations and future research directions.\n\n"
        "These are intended contributions, not completed experimental findings."
    )

    conclusion = (
        f"This draft establishes a research structure for {topic_lower}. It "
        "provides a starting point for reviewing existing work, validating a "
        "research gap, defining a methodology, and planning evaluation. Retrieved "
        "records require verification against original publications. Future work "
        "should implement the proposed method, conduct reproducible experiments, "
        "report measured results, and discuss limitations before drawing "
        "conclusions about effectiveness."
    )

    return {
        "Abstract": abstract,
        "Introduction": introduction,
        "Literature Survey": literature,
        "Research Gap and Problem Statement": research_gap,
        "Objectives": objectives,
        "Proposed Methodology": methodology,
        "Evaluation Plan": evaluation,
        "Expected Contributions": contributions,
        "Conclusion": conclusion,
        "References": "## References\n\n" + "\n\n".join(reference_lines),
    }


def assemble_markdown() -> str:
    topic = paper_state.get("topic") or "Untitled Research Paper"
    sections = paper_state.get("sections", {})
    body = "\n\n".join(
        f"## {name}\n\n{sections[name].strip()}"
        for name in SECTIONS if sections.get(name)
    )
    return f"# {topic}\n\n{body}\n"


def export_docx(markdown_text: str, output_path: Path) -> None:
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1.25)
    section.right_margin = Inches(1)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    normal.paragraph_format.line_spacing = 1.5
    normal.paragraph_format.space_after = Pt(6)

    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.paragraph_format.space_before = Pt(100)
    run = title.add_run(paper_state.get("topic") or "Research Paper")
    run.bold = True
    run.font.name = "Times New Roman"
    run.font.size = Pt(18)
    doc.add_page_break()

    for line in markdown_text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith("# "):
            continue
        if stripped.startswith("## "):
            doc.add_heading(stripped[3:], level=1)
        elif stripped.startswith("### "):
            doc.add_heading(stripped[4:], level=2)
        elif re.match(r"^\d+[\.\)]\s+", stripped):
            doc.add_paragraph(re.sub(r"^\d+[\.\)]\s+", "", stripped), style="List Number")
        else:
            doc.add_paragraph(stripped)

    doc.save(output_path)


# ---------------------------------------------------------------------
# Startup and API routes
# ---------------------------------------------------------------------
@app.on_event("startup")
def startup_event() -> None:
    try:
        store.load()
        logger.info("Startup complete. Indexed records: %s", store.index.ntotal if store.index else 0)
    except Exception:
        logger.exception("Backend startup failed")
        # Keep the API process alive so /health reports the actionable error.
        app.state.startup_error = True
        app.state.startup_error_message = "Dataset/model/index initialization failed."
        raise


@app.get("/")
def home() -> dict[str, Any]:
    return {
        "project": "AI Research Paper Generator",
        "status": "running",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
def health() -> dict[str, Any]:
    ready = store.index is not None and store.model is not None and store.df is not None
    return {
        "status": "ready" if ready else "not_ready",
        "device": store.device,
        "dataset": str(store.dataset_path) if store.dataset_path else None,
        "indexed_papers": int(store.index.ntotal) if store.index is not None else 0,
        "embedding_model": EMBEDDING_MODEL_NAME,
    }


@app.post("/retrieve")
def retrieve(request: GenerateRequest) -> dict[str, Any]:
    try:
        papers = store.retrieve(request.topic, request.top_k)
        return {"topic": request.topic, "count": len(papers), "papers": papers}
    except Exception as exc:
        logger.exception("Retrieval failed")
        raise HTTPException(status_code=503, detail=str(exc))


@app.post("/paper/generate")
def generate_paper(request: GenerateRequest) -> dict[str, Any]:
    topic = request.topic.strip()
    try:
        papers = store.retrieve(topic, request.top_k)
        sections = make_sections(topic, papers)
        paper_state.update({"topic": topic, "sections": sections, "papers": papers})
        return {
            "title": topic,
            "topic": topic,
            "sections": sections,
            "papers": papers,
            "message": "Draft created. Review and edit every section before submission.",
            "generation_type": "retrieval-assisted structured draft; not LLM-generated",
        }
    except Exception as exc:
        logger.exception("Paper generation failed")
        raise HTTPException(status_code=503, detail=str(exc))


@app.get("/paper")
def get_paper() -> dict[str, Any]:
    return {
        "title": paper_state.get("topic", ""),
        "sections": paper_state.get("sections", {}),
        "papers": paper_state.get("papers", []),
    }


@app.post("/paper/approve")
def approve_section(request: ApproveRequest) -> dict[str, Any]:
    if request.section not in SECTIONS:
        raise HTTPException(status_code=400, detail=f"Unknown section: {request.section}")
    paper_state.setdefault("sections", {})[request.section] = request.content
    return {
        "success": True,
        "section": request.section,
        "word_count": len(request.content.split()),
    }


@app.post("/paper/export")
def export_paper(request: ExportRequest) -> dict[str, str]:
    if not paper_state.get("sections"):
        raise HTTPException(status_code=400, detail="Generate a paper before exporting.")
    safe_topic = re.sub(r"[^A-Za-z0-9_-]+", "_", paper_state.get("topic", "research_paper"))[:80]
    markdown_text = assemble_markdown()

    if request.format == "md":
        path = OUTPUT_DIR / f"{safe_topic}.md"
        path.write_text(markdown_text, encoding="utf-8")
    else:
        path = OUTPUT_DIR / f"{safe_topic}.docx"
        export_docx(markdown_text, path)

    return {"filename": path.name, "path": str(path), "format": request.format}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=False)
