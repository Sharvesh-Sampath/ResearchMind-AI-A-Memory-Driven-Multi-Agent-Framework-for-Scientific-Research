from __future__ import annotations

import os
from pathlib import Path

import requests
import streamlit as st

API_URL = os.getenv("PAPER_API_URL", "http://127.0.0.1:8000").rstrip("/")
REQUEST_TIMEOUT = 180

st.set_page_config(
    page_title="AI Research Paper Generator",
    page_icon="📚",
    layout="wide",
)

st.title("AI Research Paper Generator")
st.caption(
    "Retrieve relevant arXiv records, build a structured research-paper draft, "
    "edit each section, and export Markdown or DOCX."
)

def api_request(method: str, endpoint: str, **kwargs):
    url = f"{API_URL}{endpoint}"
    try:
        response = requests.request(
            method,
            url,
            timeout=REQUEST_TIMEOUT,
            **kwargs,
        )
        response.raise_for_status()
        return response.json()
    except requests.exceptions.ConnectionError:
        st.error(
            "Cannot connect to the FastAPI backend. Start main.py in a separate "
            "terminal and confirm http://127.0.0.1:8000/health is reachable."
        )
    except requests.exceptions.Timeout:
        st.error("The backend request timed out. The first dataset/index load can take time.")
    except requests.exceptions.HTTPError as exc:
        try:
            detail = response.json().get("detail", str(exc))
        except Exception:
            detail = str(exc)
        st.error(f"Backend error: {detail}")
    except Exception as exc:
        st.error(f"Unexpected error: {exc}")
    return None


if "sections" not in st.session_state:
    st.session_state.sections = {}
if "papers" not in st.session_state:
    st.session_state.papers = []
if "topic" not in st.session_state:
    st.session_state.topic = ""
if "generated" not in st.session_state:
    st.session_state.generated = False

with st.sidebar:
    st.header("Backend status")
    if st.button("Check backend"):
        health = api_request("GET", "/health")
        if health:
            st.session_state.health = health
    if "health" in st.session_state:
        health = st.session_state.health
        st.write(f"Status: **{health.get('status', 'unknown')}**")
        st.write(f"Device: `{health.get('device', 'unknown')}`")
        st.write(f"Indexed papers: **{health.get('indexed_papers', 0):,}**")
        if health.get("dataset"):
            st.caption(health["dataset"])
    st.divider()
    st.caption("API documentation")
    st.markdown(f"[Open FastAPI docs]({API_URL}/docs)")

st.subheader("1. Enter your research topic")
topic = st.text_area(
    "Research topic",
    value=st.session_state.topic,
    height=90,
    placeholder="Example: Mamba-Based Early Detection of Cybersecurity Threats Using Network Traffic Analysis",
)
top_k = st.slider("Number of related papers to retrieve", min_value=5, max_value=15, value=10)

if st.button("Generate research paper draft", type="primary", use_container_width=True):
    if len(topic.strip()) < 5:
        st.warning("Enter a research topic with at least 5 characters.")
    else:
        with st.spinner("Retrieving relevant papers and preparing the draft..."):
            result = api_request(
                "POST",
                "/paper/generate",
                json={"topic": topic.strip(), "top_k": top_k},
            )
        if result:
            st.session_state.topic = result.get("topic", topic.strip())
            st.session_state.sections = result.get("sections", {})
            st.session_state.papers = result.get("papers", [])
            st.session_state.generated = True
            st.success(result.get("message", "Draft generated."))
            st.info(result.get("generation_type", ""))

if st.session_state.generated:
    st.divider()
    st.subheader("2. Retrieved research papers")
    papers = st.session_state.papers
    st.write(f"Retrieved **{len(papers)}** candidate records.")
    if papers:
        for i, paper in enumerate(papers, 1):
            title_text = paper.get("title") or "Untitled"
            with st.expander(f"{i}. {title_text} — similarity {paper.get('score', '')}"):
                st.write(f"**Authors:** {paper.get('authors') or 'Not available'}")
                st.write(f"**Published:** {paper.get('date') or 'Not available'}")
                st.write(f"**Record ID:** {paper.get('id') or 'Not available'}")
                st.write(paper.get("summary") or "No summary available.")

    st.divider()
    st.subheader("3. Review and edit paper sections")
    st.warning(
        "This version uses semantic retrieval and structured text templates. "
        "It does not currently run a generative LLM or train a Mamba model. "
        "Verify references and all literature claims against the original papers."
    )

    section_names = list(st.session_state.sections.keys())
    for section_name in section_names:
        with st.expander(section_name, expanded=(section_name == "Abstract")):
            edited = st.text_area(
                f"Edit {section_name}",
                value=st.session_state.sections.get(section_name, ""),
                height=260,
                key=f"section_{section_name}",
            )
            if st.button(f"Save {section_name}", key=f"save_{section_name}"):
                result = api_request(
                    "POST",
                    "/paper/approve",
                    json={"section": section_name, "content": edited},
                )
                if result and result.get("success"):
                    st.session_state.sections[section_name] = edited
                    st.success(f"{section_name} saved.")

    st.divider()
    st.subheader("4. Export your research paper")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Prepare Markdown file", use_container_width=True):
            result = api_request("POST", "/paper/export", json={"format": "md"})
            if result:
                file_path = Path(result["path"])
                if file_path.exists():
                    st.download_button(
                        "Download Markdown",
                        data=file_path.read_bytes(),
                        file_name=result["filename"],
                        mime="text/markdown",
                        use_container_width=True,
                    )
                else:
                    st.error("The backend created no accessible export file.")
    with col2:
        if st.button("Prepare DOCX file", use_container_width=True):
            result = api_request("POST", "/paper/export", json={"format": "docx"})
            if result:
                file_path = Path(result["path"])
                if file_path.exists():
                    st.download_button(
                        "Download DOCX",
                        data=file_path.read_bytes(),
                        file_name=result["filename"],
                        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
                        use_container_width=True,
                    )
                else:
                    st.error("The backend created no accessible export file.")
