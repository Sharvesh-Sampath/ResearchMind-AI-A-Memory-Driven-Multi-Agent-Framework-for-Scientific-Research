# Mamba-Based Early Detection of Cybersecurity Threats Using Network Traffic Analysis

Early detection of cybersecurity threats is essential for protecting
networked systems against evolving attacks. Traditional detection
approaches may struggle to identify complex temporal patterns in
high-volume network traffic and emerging attack behaviours. This study
proposes investigating Mamba-based sequence modelling for early
cybersecurity threat detection using network traffic analysis. The
research will examine how state-space sequence modelling can represent
traffic patterns and support timely identification of suspicious
activities. Relevant studies on deep-learning-based intrusion detection,
temporal modelling, and cybersecurity analytics will be reviewed to
identify the research gap and guide the proposed framework. The evaluation
plan will consider appropriate intrusion-detection datasets and measures
such as precision, recall, F1-score, false-positive rate, and detection
latency, subject to dataset availability and experimental design. The
study aims to assess whether Mamba-based modelling offers useful
advantages for sequential network analysis compared with suitable
baselines. No performance improvement is claimed before experiments are
conducted. The expected contribution is an evidence-grounded framework
and evaluation methodology for investigating efficient, timely
cybersecurity threat detection.

## 1. Introduction

The rapid expansion of interconnected digital systems has increased the
importance of reliable cybersecurity monitoring. Networks supporting
cloud services, enterprise applications, financial transactions, healthcare,
and critical infrastructure generate substantial volumes of traffic.
These environments face threats including intrusion attempts, malware
communication, reconnaissance, denial-of-service activity, and previously
unseen attack patterns. Detecting suspicious behaviour early can help
reduce response time and limit potential damage.

Network intrusion detection traditionally relies on rule-based signatures,
statistical analysis, or machine-learning classifiers. Signature-based
systems can be effective against known attacks but may fail to recognise
previously unseen threats. Conventional machine-learning approaches also
depend on the quality of engineered features and representative training
data. Deep-learning methods offer opportunities to learn complex traffic
representations, although they can require substantial computational
resources and may encounter difficulties modelling long sequences or
adapting to changing network behaviour.

Sequence modelling is particularly relevant because network traffic is
not simply a collection of independent observations. Packet characteristics,
flow statistics, event ordering, and changes in communication patterns can
contain temporal information associated with malicious activity. Models
that efficiently represent these relationships may support earlier detection.
Mamba, a selective state-space sequence-model architecture, is therefore
a candidate for investigation in network traffic analysis. Its suitability
for cybersecurity detection must be established experimentally rather than
assumed in advance.

The proposed research investigates Mamba-based sequence modelling for
early cybersecurity threat detection using network traffic data. It will
examine how traffic features can be represented as sequences, how a model
can distinguish suspicious from benign behaviour, and how detection quality
and timeliness can be evaluated. Relevant literature on deep-learning-based
intrusion detection, temporal modelling, and cybersecurity analytics will
be reviewed to identify established methods, limitations, and research
opportunities. The dataset and baseline methods will be selected according
to availability, reproducibility, and the scope of the research.

Evaluation will consider measures such as precision, recall, F1-score,
false-positive rate, and detection latency. Where suitable data and
baselines are available, experiments will investigate whether the proposed
approach provides useful trade-offs among detection quality, processing
cost, and timeliness. No performance improvement is assumed before
evaluation.

The main aim is to establish and assess a reproducible framework for
investigating Mamba-based early threat detection from network traffic.
The study is intended to contribute a clearly defined modelling pipeline,
a source-grounded analysis of related work, and an evaluation plan that
can support future research in efficient and timely intrusion detection.

## 2. Literature Survey


### Network Anomaly and Intrusion Detection

[3] **Detecting Network Anomalies using Rule-based machine learning within
  SNMP-MIB dataset**. One of the most effective threats that targeting cybercriminals to limit
network performance is Denial of Service (DOS) attack. Thus, data security,
completeness and efficiency could be greatly damaged by this type of attacks.
This paper developed a network traffic system that relies on adopted dataset to
differentiate the DOS attacks from normal traffic. The detection model is built
with five Rule-based machine learning classifiers (DecisionTable, JRip, OneR,
PART and ZeroR). The findings have shown that the ICMP variables are
implemented in the identification of ICMP attack, HTTP flood attack, and
Slowloris at a high accuracy of approximately 99.7% using PART classifier. In
addition, PART classifier has succeeded in classifying normal traffic from
different DOS attacks at 100%. (Dataset record ID: abs-2002.02368v1).

[9] **Identifying Relevant Features of CSE-CIC-IDS2018 Dataset for the
  Development of an Intrusion Detection System**. Intrusion detection systems (IDSs) are essential elements of IT systems.
Their key component is a classification module that continuously evaluates some
features of the network traffic and identifies possible threats. Its efficiency
is greatly affected by the right selection of the features to be monitored.
Therefore, the identification of a minimal set of features that are necessary
to safely distinguish malicious traffic from benign traffic is indispensable in
the course of the development of an IDS. This paper presents the preprocessing
and feature selection workflow as well as its results in the case of the
CSE-CIC-IDS2018 on AWS dataset, focusing on five attack types. To identify the
relevant features, six feature selection methods were applied, and the final
ranking of the features was elaborated based on their average score. Next,
several subsets of the features were formed based on different ranking
threshold values, and each subset was tried with five classification algorithms
to determine the optimal feature set for each attack type. During the
evaluation, four widely used metrics were taken into consideration. (Dataset record ID: abs-2307.11544v1).

[10] **Machine Learning for Cyber-Attack Identification from Traffic Flows**. This paper presents our simulation of cyber-attacks and detection strategies on the traffic control system in Daytona Beach, FL. using Raspberry Pi virtual machines and the OPNSense firewall, along with traffic dynamics from SUMO and exploitation via the Metasploit framework. We try to answer the research questions: are we able to identify cyber attacks by only analyzing traffic flow patterns. In this research, the cyber attacks are focused particularly when lights are randomly turned all green or red at busy intersections by adversarial attackers. Despite challenges stemming from imbalanced data and overlapping traffic patterns, our best model shows 85\% accuracy when detecting intrusions purely using traffic flow statistics. Key indicators for successful detection included occupancy, jam length, and halting durations. (Dataset record ID: abs-2505.01489v1).

[11] **Cyber Attack Detection thanks to Machine Learning Algorithms**. Cybersecurity attacks are growing both in frequency and sophistication over
the years. This increasing sophistication and complexity call for more
advancement and continuous innovation in defensive strategies. Traditional
methods of intrusion detection and deep packet inspection, while still largely
used and recommended, are no longer sufficient to meet the demands of growing
security threats. As computing power increases and cost drops, Machine Learning
is seen as an alternative method or an additional mechanism to defend against
malwares, botnets, and other attacks. This paper explores Machine Learning as a
viable solution by examining its capabilities to classify malicious traffic in
a network.
  First, a strong data analysis is performed resulting in 22 extracted features
from the initial Netflow datasets. All these features are then compared with
one another through a feature selection process. Then, our approach analyzes
five different machine learning algorithms against NetFlow dataset containing
common botnets. The Random Forest Classifier succeeds in detecting more than
95% of the botnets in 8 out of 13 scenarios and more than 55% in the most
difficult datasets. Finally, insight is given to improve and generalize the
results, especially through a bootstrapping technique. (Dataset record ID: abs-2001.06309v1).

[12] **Few-Shot Network Intrusion Detection Using Online Triplet Mining**. Network intrusion detection systems play a vital role in protecting networks by detecting malicious network traffic which can then be investigated by a cybersecurity operations centre. State-of-the-art approaches utilise supervised machine learning methods to train a classification model to recognise known cyberattacks; however, these models require a large labelled dataset to train and show poor performance when trained on smaller datasets. In an attempt to address this shortcoming, anomaly detection models learn the distribution of benign traffic and flag non-conforming traffic as malicious. While these methods do not require malicious examples to train, they suffer from high false-positive rates rendering them impractical. As a result, networks may be particularly vulnerable when there are insufficient labelled instances of a specific attack class to train an effective classifier. This often occurs in newly established networks or when previously unseen types of attacks emerge. To address this challenge, this work proposes the use of a triplet network, utilising online triplet mining and a KNN classifier, which is able to perform few-shot classification, enabling effective intrusion detection after being trained on a limited number of malicious examples. Various online triplet mining algorithms were explored and model design choices, such as the inference algorithm and optimised distance metrics, were compared and evaluated through a series of ablation studies. The final model was compared against other state-of-the-art approaches in few-shot binary and multiclass classification, where the proposed approach was found to be competitive with existing methods when trained on as little as 10 malicious samples of each class. (Dataset record ID: abs-2605.17530v1).


### Temporal and Mamba-Based Modelling

[2] **MamNet: A Novel Hybrid Model for Time-Series Forecasting and Frequency Pattern Analysis in Network Traffic**. The abnormal fluctuations in network traffic may indicate potential security threats or system failures. Therefore, efficient network traffic prediction and anomaly detection methods are crucial for network security and traffic management. This paper proposes a novel network traffic prediction and anomaly detection model, MamNet, which integrates time-domain modeling and frequency-domain feature extraction. The model first captures the long-term dependencies of network traffic through the Mamba module (time-domain modeling), and then identifies periodic fluctuations in the traffic using Fourier Transform (frequency-domain feature extraction). In the feature fusion layer, multi-scale information is integrated to enhance the model's ability to detect network traffic anomalies. Experiments conducted on the UNSW-NB15 and CAIDA datasets demonstrate that MamNet outperforms several recent mainstream models in terms of accuracy, recall, and F1-Score. Specifically, it achieves an improvement of approximately 2% to 4% in detection performance for complex traffic patterns and long-term trend detection. The results indicate that MamNet effectively captures anomalies in network traffic across different time scales and is suitable for anomaly detection tasks in network security and traffic management. Future work could further optimize the model structure by incorporating external network event information, thereby improving the model's adaptability and stability in complex network environments. (Dataset record ID: abs-2507.00304v1).

[6] **Temporal Analysis of NetFlow Datasets for Network Intrusion Detection Systems**. This paper investigates the temporal analysis of NetFlow datasets for machine learning (ML)-based network intrusion detection systems (NIDS). Although many previous studies have highlighted the critical role of temporal features, such as inter-packet arrival time and flow length/duration, in NIDS, the currently available NetFlow datasets for NIDS lack these temporal features. This study addresses this gap by creating and making publicly available a set of NetFlow datasets that incorporate these temporal features [1]. With these temporal features, we provide a comprehensive temporal analysis of NetFlow datasets by examining the distribution of various features over time and presenting time-series representations of NetFlow features. This temporal analysis has not been previously provided in the existing literature. We also borrowed an idea from signal processing, time frequency analysis, and tested it to see how different the time frequency signal presentations (TFSPs) are for various attacks. The results indicate that many attacks have unique patterns, which could help ML models to identify them more easily. (Dataset record ID: abs-2503.04404v2).

[13] **MambaNetBurst: Direct Byte-level Network Traffic Classification without Tokenization or Pretraining**. We present MambaNetBurst, a compact tokenizer-free byte-level sequence classifier for network burst classification based on a Mamba-2 backbone. In contrast to most recent strong traffic-classification and intrusion-detection approaches, our method operates directly on raw packet bytes, avoids tokenization, patching, and heavy engineered multimodal representations, and does not require any self-supervised pre-training stage. Given a packet flow, we form a fixed-length burst from the first few packets, embed the resulting byte sequence appending a learnable CLS token, and process it with a stack of residual pre-normalized Mamba-2 blocks for end-to-end supervised classification. Across six public benchmarks spanning encrypted mobile app identification, VPN/Tor traffic classification, malware traffic classification, and IoT attack traffic, MambaNetBurst achieves consistently strong results and is competitive with, or outperforms, substantially heavier and often pre-trained baselines. Our ablation study shows that preserving byte-level temporal resolution is critical, that early downsampling through striding is consistently harmful, and that moderate state sizes are sufficient for robust generalization.
  We further show that Mamba-2, despite its more constrained transition structure relative to Mamba-1, remains highly effective for packet-byte modeling while providing clear efficiency advantages, particularly in training speed. Overall, our results demonstrate that direct **undiluted** byte-to-classification learning with compact selective state space models is a practical, effective and novel direction for efficient, deployable traffic analysis that bypasses the complexity of pre-training pipelines even over highly optimized linear attention architectures. (Dataset record ID: abs-2605.11034v1).


### Network Representation and Threat Analysis

[1] **Dynamic Risk Assessment by Bayesian Attack Graphs and Process Mining**. While attack graphs are useful for identifying major cybersecurity threats affecting a system, they do not provide operational support for determining the likelihood of having a known vulnerability exploited, or that critical system nodes are likely to be compromised. In this paper, we perform dynamic risk assessment by combining Bayesian Attack Graphs (BAGs) and online monitoring of system behavior through process mining. Specifically, the proposed approach applies process mining techniques to characterize malicious network traffic and derive evidence regarding the probability of having a vulnerability actively exploited. This evidence is then provided to a BAG, which updates its conditional probability tables accordingly, enabling dynamic assessment of vulnerability exploitation. We apply our method to a cybersecurity testbed instantiating several machines deployed on different subnets and affected by several CVE vulnerabilities. The testbed is stimulated with both benign traffic and malicious behavior, which simulates network attack patterns aimed at exploiting the CVE vulnerabilities. The results indicate that our proposal effectively detects whether vulnerabilities are being actively exploited, allowing for an updated assessment of the probability of system compromise. (Dataset record ID: abs-2604.18080v1).

[5] **GPML: Graph Processing for Machine Learning**. The dramatic increase of complex, multi-step, and rapidly evolving attacks in dynamic networks involves advanced cyber-threat detectors. The GPML (Graph Processing for Machine Learning) library addresses this need by transforming raw network traffic traces into graph representations, enabling advanced insights into network behaviors. The library provides tools to detect anomalies in interaction and community shifts in dynamic networks. GPML supports community and spectral metrics extraction, enhancing both real-time detection and historical forensics analysis. This library supports modern cybersecurity challenges with a robust, graph-based approach. (Dataset record ID: abs-2505.08964v1).

[8] **Improving Network Threat Detection by Knowledge Graph, Large Language Model, and Imbalanced Learning**. Network threat detection has been challenging due to the complexities of attack activities and the limitation of historical threat data to learn from. To help enhance the existing practices of using analytics, machine learning, and artificial intelligence methods to detect the network threats, we propose an integrated modelling framework, where Knowledge Graph is used to analyze the users' activity patterns, Imbalanced Learning techniques are used to prune and weigh Knowledge Graph, and LLM is used to retrieve and interpret the users' activities from Knowledge Graph. The proposed framework is applied to Agile Threat Detection through Online Sequential Learning. The preliminary results show the improved threat capture rate by 3%-4% and the increased interpretabilities of risk predictions based on the users' activities. (Dataset record ID: abs-2501.16393v2).

[15] **Revisiting Network Traffic Analysis: Compatible network flows for ML models**. To ensure that Machine Learning (ML) models can perform a robust detection and classification of cyberattacks, it is essential to train them with high-quality datasets with relevant features. However, it can be difficult to accurately represent the complex traffic patterns of an attack, especially in Internet-of-Things (IoT) networks. This paper studies the impact that seemingly similar features created by different network traffic flow exporters can have on the generalization and robustness of ML models. In addition to the original CSV files of the Bot-IoT, IoT-23, and CICIoT23 datasets, the raw network packets of their PCAP files were analysed with the HERA tool, generating new labelled flows and extracting consistent features for new CSV versions. To assess the usefulness of these new flows for intrusion detection, they were compared with the original versions and were used to fine-tune multiple models. Overall, the results indicate that directly analysing and preprocessing PCAP files, instead of just using the commonly available CSV files, enables the computation of more relevant features to train bagging and gradient boosting decision tree ensembles. It is important to continue improving feature extraction and feature selection processes to make different datasets more compatible and enable a trustworthy evaluation and comparison of the ML models used in cybersecurity solutions. (Dataset record ID: abs-2511.08345v1).


### Adaptive and Applied Network Security

[4] **Strategic Planning for Network Data Analysis**. As network traffic monitoring software for cybersecurity, malware detection,
and other critical tasks becomes increasingly automated, the rate of alerts and
supporting data gathered, as well as the complexity of the underlying model,
regularly exceed human processing capabilities. Many of these applications
require complex models and constituent rules in order to come up with decisions
that influence the operation of entire systems. In this paper, we motivate the
novel "strategic planning" problem -- one of gathering data from the world and
applying the underlying model of the domain in order to come up with decisions
that will monitor the system in an automated manner. We describe our use of
automated planning methods to this problem, including the technique that we
used to solve it in a manner that would scale to the demands of a real-time,
real world scenario. We then present a PDDL model of one such application
scenario related to network administration and monitoring, followed by a
description of a novel integrated system that was built to accept generated
plans and to continue the execution process. Finally, we present evaluations of
two different automated planners and their different capabilities with our
integrated system, both on a six-month window of network data, and using a
simulator. (Dataset record ID: abs-1305.2561v1).

[7] **MLDAS: Machine Learning Dynamic Algorithm Selection for Software-Defined Networking Security**. Network security is a critical concern in the digital landscape of today, with users demanding secure browsing experiences and protection of their personal data. This study explores the dynamic integration of Machine Learning (ML) algorithms with Software-Defined Networking (SDN) controllers to enhance network security through adaptive decision mechanisms. The proposed approach enables the system to dynamically choose the most suitable ML algorithm based on the characteristics of the observed network traffic. This work examines the role of Intrusion Detection Systems (IDS) as a fundamental component of secure communication networks and discusses the limitations of SDN-based attack detection mechanisms. The proposed framework uses adaptive model selection to maintain reliable intrusion detection under varying network conditions. The study highlights the importance of analyzing traffic-type-based metrics to define effective classification rules and enhance the performance of ML models. Additionally, it addresses the risks of overfitting and underfitting, underscoring the critical role of hyperparameter tuning in optimizing model accuracy and generalization. The central contribution of this work is an automated mechanism that adaptively selects the most suitable ML algorithm according to real-time network conditions, prioritizing detection robustness and operational feasibility within SDN environments. (Dataset record ID: abs-2604.14957v1).

[14] **A Virtual Cybersecurity Department for Securing Digital Twins in Water Distribution Systems**. Digital twins (DTs) help improve real-time monitoring and decision-making in water distribution systems. However, their connectivity makes them easy targets for cyberattacks such as scanning, denial-of-service (DoS), and unauthorized access. Small and medium-sized enterprises (SMEs) that manage these systems often do not have enough budget or staff to build strong cybersecurity teams. To solve this problem, we present a Virtual Cybersecurity Department (VCD), an affordable and automated framework designed for SMEs. The VCD uses open-source tools like Zabbix for real-time monitoring, Suricata for network intrusion detection, Fail2Ban to block repeated login attempts, and simple firewall settings. To improve threat detection, we also add a machine-learning-based IDS trained on the OD-IDS2022 dataset using an improved ensemble model. This model detects cyber threats such as brute-force attacks, remote code execution (RCE), and network flooding, with 92\% accuracy and fewer false alarms. Our solution gives SMEs a practical and efficient way to secure water systems using low-cost and easy-to-manage tools. (Dataset record ID: abs-2504.20266v1).

## 3. Research Gap and Problem Statement

The reviewed literature explores network intrusion detection through
machine-learning classifiers, temporal traffic analysis, graph-based
representations, adaptive model selection, and Mamba-based sequence
modelling. These studies show that traffic features, temporal patterns,
and appropriate data representation are important for detecting network
anomalies and malicious activity.

However, several questions remain relevant to the proposed study. First,
detection quality and early detection are not identical objectives: a
model may classify a complete traffic flow correctly but still require
information that becomes available only later. Second, network traffic
datasets differ in feature extraction, temporal information, class
balance, and flow-generation procedures, which can affect the reliability
of comparisons. Third, although existing work investigates Mamba-based
traffic analysis, its suitability for the specific task of early
cybersecurity threat detection must be evaluated under a clearly defined
experimental setup rather than assumed from results on related tasks.

The proposed research will therefore investigate whether a Mamba-based
sequence model can identify suspicious network activity using traffic
information available early in a flow. It will define how traffic records
are converted into sequences, establish suitable comparison methods, and
evaluate detection performance alongside latency and computational cost.
The study will also consider class imbalance and the possibility of
false-positive alerts.

The central problem is to determine whether Mamba-based sequence modelling
provides a useful and reproducible balance between early threat detection,
classification quality, and processing efficiency on an appropriate
network-traffic dataset. The exact research gap will be refined after
checking the full texts, datasets, and experimental settings of the
relevant studies.

## 4. Research Objectives

The primary objective of this research is to investigate the suitability
of Mamba-based sequence modelling for early cybersecurity threat detection
using network traffic analysis.

The specific objectives are:

1. To review existing research on network intrusion detection, deep
   learning, temporal sequence modelling, and Mamba-based approaches.

2. To identify a suitable network traffic dataset containing benign and
   malicious traffic records for experimental evaluation.

3. To design a preprocessing pipeline that cleans traffic records,
   selects relevant features, and represents network activity as
   sequences suitable for modelling.

4. To investigate a Mamba-based sequence modelling approach for
   distinguishing suspicious network activity from benign behaviour.

5. To establish appropriate baseline methods for comparison, subject to
   dataset availability and implementation feasibility.

6. To evaluate detection performance using precision, recall, F1-score,
   false-positive rate, and other relevant metrics.

7. To investigate early detection capability by examining performance
   using traffic information available at different stages of a flow.

8. To assess computational requirements and detection latency to
   understand the practical trade-offs of the proposed approach.

9. To document the experimental setup, limitations, and findings in a
   reproducible research framework.

## 5. Proposed Methodology

The proposed methodology investigates Mamba-based sequence modelling
for early cybersecurity threat detection using network traffic analysis.
The workflow consists of dataset selection, preprocessing, sequence
construction, model development, baseline comparison, and evaluation.

### 5.1 Dataset Selection

A publicly available network intrusion detection dataset containing
benign and malicious traffic will be selected. The choice will depend
on access, feature availability, class distribution, documentation,
and suitability for temporal analysis. Dataset details and label
definitions will be documented before experimentation.

### 5.2 Data Preprocessing

The selected dataset will be inspected for missing values, duplicate
records, inconsistent labels, and non-numeric features. Categorical
features will be encoded where necessary, and numerical features will
be scaled using parameters fitted only on the training data. Data
leakage will be avoided by separating training, validation, and test
data before fitting preprocessing transformations.

### 5.3 Traffic Sequence Construction

Relevant traffic records or flow features will be organised into
sequences that preserve meaningful temporal order where timestamps
or flow-order information are available. If the dataset does not
support reliable temporal ordering, this limitation will be reported
and the early-detection claim will be restricted accordingly.

### 5.4 Mamba-Based Model

A Mamba-based sequence model will be investigated to learn patterns
from the constructed traffic sequences and classify activity as
benign or malicious, or into available attack categories. The model
configuration, training procedure, and implementation requirements
will be documented. Successful execution depends on resolving the
Mamba installation and compatibility requirements in the experimental
environment; model performance will not be assumed in advance.

### 5.5 Baseline Comparison

Where feasible, the proposed approach will be compared with suitable
baseline classifiers or sequence models using the same data splits
and evaluation conditions. Comparisons will account for class
imbalance and differences in computational requirements.

### 5.6 Evaluation

Evaluation will use precision, recall, F1-score, false-positive rate,
and a confusion matrix. Early-detection capability will be examined
using progressively available traffic information where the dataset
supports this analysis. Inference latency and computational cost will
also be recorded when they can be measured reliably.

### 5.7 Reproducibility and Limitations

The experiment will document dataset versions, preprocessing steps,
model settings, random seeds, evaluation procedures, and limitations.
Results will be reported only after experiments are completed.
Any unavailable temporal information, implementation constraints,
or dataset limitations will be stated explicitly.

## 6. Evaluation Plan

The proposed framework will be evaluated to examine its classification
performance, early-detection capability, and computational efficiency
on a suitable network intrusion detection dataset.

### 6.1 Experimental Setup

The dataset will be divided into training, validation, and test sets.
Preprocessing parameters will be fitted on the training data only.
Where timestamps or related flow identifiers are available, data will
be split carefully to reduce leakage between related traffic records.
The selected dataset, label definitions, sequence length, and model
configuration will be documented for reproducibility.

### 6.2 Classification Metrics

Precision, recall, and F1-score will be used to assess the model's
ability to identify malicious traffic. The confusion matrix will
summarise correct and incorrect classifications, while the
false-positive rate will measure how often benign traffic is
incorrectly flagged as malicious. Because attack classes may be
imbalanced, macro-averaged metrics will be considered where applicable.

### 6.3 Early-Detection Assessment

If the dataset supports meaningful temporal ordering, the model will
be evaluated using traffic information available at different stages
of a flow. The aim is to examine whether threats can be identified
before the complete flow is observed. Detection latency and the amount
of traffic required for a decision will be recorded when measurable.
If temporal information is unavailable, this evaluation will be
reported as a limitation rather than presented as a completed result.

### 6.4 Baseline Comparison

The Mamba-based approach will be compared with suitable baseline
methods where implementation and dataset conditions permit. Models
will use consistent data splits and comparable evaluation metrics.
Any differences in preprocessing, training resources, or parameter
settings will be documented.

### 6.5 Computational Efficiency

Inference time, model size, and resource consumption will be measured
where reliable measurements are available. These results will help
assess the practical trade-offs between detection quality and
computational cost.

### 6.6 Reporting and Reproducibility

Results will be presented in tables and, where useful, charts showing
classification metrics and computational measurements. No numerical
results will be inserted before the experiments are conducted.
The final discussion will identify limitations, threats to validity,
and opportunities for future improvement.

## 7. Expected Contributions

This research is expected to contribute to the investigation of
Mamba-based sequence modelling for early cybersecurity threat
detection using network traffic analysis.

First, the study will define a reproducible workflow for preparing
network traffic data, selecting relevant features, constructing
sequences, and training a sequence-based detection model.

Second, it will provide an experimental framework for investigating
Mamba-based modelling on an appropriate intrusion detection dataset.
The framework will document dataset characteristics, preprocessing
decisions, model configuration, and experimental limitations.

Third, the study will evaluate detection quality using precision,
recall, F1-score, false-positive rate, and confusion-matrix analysis.
Where temporal data permits, it will also examine early-detection
capability and detection latency.

Fourth, comparisons with suitable baseline methods will help clarify
the potential strengths and limitations of the proposed approach.
Computational measurements, where available, will support discussion
of the trade-offs between detection performance and resource use.

Finally, the research will identify unresolved challenges and future
directions for applying sequence models to cybersecurity monitoring.
These contributions are expected outcomes; their practical value
will be established only after implementation and experimental
evaluation are completed.

## 8. Conclusion

Early cybersecurity threat detection is an important challenge in
network security because malicious activity may evolve rapidly and
generate complex traffic patterns. This research proposes investigating
Mamba-based sequence modelling as an approach to analysing network
traffic and identifying suspicious behaviour at an early stage.

The proposed framework covers dataset selection, data preprocessing,
traffic sequence construction, model development, baseline comparison,
and evaluation. Precision, recall, F1-score, false-positive rate,
detection latency, and computational requirements will be considered
to assess the approach from both detection and practical perspectives.
The validity of early-detection claims will depend on the availability
of meaningful temporal information in the selected dataset.

The study does not assume that Mamba will outperform existing methods.
Its effectiveness must be established through reproducible experiments
and comparisons under consistent evaluation conditions. Implementation
constraints, dataset limitations, class imbalance, and potential data
leakage will also need careful consideration.

Overall, this research aims to establish a systematic basis for
evaluating Mamba-based sequence modelling for cybersecurity threat
detection. The findings, once experiments are completed, may help
clarify its potential benefits, limitations, and suitability for
network traffic analysis.

## 9. References

[1] ['Francesco Vitale', 'Simone Guarino', 'Stefano Perone', 'Massimiliano Rak', 'Nicola Mazzocca'], "Dynamic Risk Assessment by Bayesian Attack Graphs and Process Mining," arXiv:2604.18080, 04/20/26. https://arxiv.org/abs/2604.18080

[2] ['Yujun Zhang', 'Runlong Li', 'Xiaoxiang Liang', 'Xinhao Yang', 'Tian Su', 'Bo Liu', 'Yan Zhou'], "MamNet: A Novel Hybrid Model for Time-Series Forecasting and Frequency Pattern Analysis in Network Traffic," arXiv:2507.00304, 06/30/25. https://arxiv.org/abs/2507.00304

[3] ['Abdalrahman Hwoij', 'Mouhammd Al-kasassbeh', 'Mustafa Al-Fayoumi'], "Detecting Network Anomalies using Rule-based machine learning within   SNMP-MIB dataset," arXiv:2002.02368, 1/18/20. https://arxiv.org/abs/2002.02368

[4] ['Kartik Talamadupula', 'Octavian Udrea', 'Anton Riabov', 'Anand Ranganathan'], "Strategic Planning for Network Data Analysis," arXiv:1305.2561, 5/12/13. https://arxiv.org/abs/1305.2561

[5] ['Majed Jaber', 'Julien Michel', 'Nicolas Boutry', 'Pierre Parrend'], "GPML: Graph Processing for Machine Learning," arXiv:2505.08964, 05/13/25. https://arxiv.org/abs/2505.08964

[6] ['Majed Luay', 'Siamak Layeghy', 'Seyedehfaezeh Hosseininoorbin', 'Mohanad Sarhan', 'Nour Moustafa', 'Marius Portmann'], "Temporal Analysis of NetFlow Datasets for Network Intrusion Detection Systems," arXiv:2503.04404, 03/06/25. https://arxiv.org/abs/2503.04404

[7] ['Pablo Benlloch', 'Oscar Romero', 'Antonio Leon', 'Jaime Lloret'], "MLDAS: Machine Learning Dynamic Algorithm Selection for Software-Defined Networking Security," arXiv:2604.14957, 04/16/26. https://arxiv.org/abs/2604.14957

[8] ['Lili Zhang', 'Quanyan Zhu', 'Herman Ray', 'Ying Xie'], "Improving Network Threat Detection by Knowledge Graph, Large Language Model, and Imbalanced Learning," arXiv:2501.16393, 01/26/25. https://arxiv.org/abs/2501.16393

[9] ['László Göcs', 'Zsolt Csaba Johanyák'], "Identifying Relevant Features of CSE-CIC-IDS2018 Dataset for the   Development of an Intrusion Detection System," arXiv:2307.11544, 7/21/23. https://arxiv.org/abs/2307.11544

[10] ['Yujing Zhou', 'Marc L. Jacquet', 'Robel Dawit', 'Skyler Fabre', 'Dev Sarawat', 'Faheem Khan', 'Madison Newell', 'Yongxin Liu', 'Dahai Liu', 'Hongyun Chen', 'Jian Wang', 'Huihui Wang'], "Machine Learning for Cyber-Attack Identification from Traffic Flows," arXiv:2505.01489, 05/02/25. https://arxiv.org/abs/2505.01489

[11] ['Antoine Delplace', 'Sheryl Hermoso', 'Kristofer Anandita'], "Cyber Attack Detection thanks to Machine Learning Algorithms," arXiv:2001.06309, 1/17/20. https://arxiv.org/abs/2001.06309

[12] ['Jack Wilkie', 'Hanan Hindy', 'Christos Tachtatzis', 'Miroslav Bures', 'Robert Atkinson'], "Few-Shot Network Intrusion Detection Using Online Triplet Mining," arXiv:2605.17530, 05/17/26. https://arxiv.org/abs/2605.17530

[13] ['Gayan K. Kulatilleke', 'Siamak Layeghy', 'Mahsa Baktashmotlagh', 'Marius Portmann'], "MambaNetBurst: Direct Byte-level Network Traffic Classification without Tokenization or Pretraining," arXiv:2605.11034, 05/11/26. https://arxiv.org/abs/2605.11034

[14] ['Mohammadhossein Homaei', 'Agustin Di Bartolo', 'Oscar Mogollon-Gutierrez', 'Fernando Broncano Morgado', 'Pablo Garcia Rodriguez'], "A Virtual Cybersecurity Department for Securing Digital Twins in Water Distribution Systems," arXiv:2504.20266, 04/28/25. https://arxiv.org/abs/2504.20266

[15] ['João Vitorino', 'Daniela Pinto', 'Eva Maia', 'Ivone Amorim', 'Isabel Praça'], "Revisiting Network Traffic Analysis: Compatible network flows for ML models," arXiv:2511.08345, 11/11/25. https://arxiv.org/abs/2511.08345
