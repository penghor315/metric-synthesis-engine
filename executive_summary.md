# Executive Summary: Automated Metric Synthesis Engine

## 1. Context & Objective
In modern business intelligence, speed and accuracy are paramount. Traditional reporting workflows are manual and time-consuming, whilst purely generative AI solutions often suffer from "hallucination"—inventing numbers or misinterpreting trends.

This project delivers a **Metric Synthesis Engine**: a lightweight, automated prototype that bridges this gap. It combines the rigorous computational precision of Python with the semantic reasoning of Large Language Models (LLMs) to produce strategic business reports on BMW sales data.

## 2. Technical Architecture
The solution utilises a **Split-Stack Architecture** to ensure reliability.

### A. The Deterministic Layer (The "Calculator")
We treat Python (Pandas/NumPy) as the "Source of Truth". All quantitative work is handled here:
* **Data Aggregation:** Grouping sales by Model, Region, and Fuel Type.
* **Trend Analysis:** Calculating year-over-year growth rates.
* **Correlation:** mathematically verifying price elasticity (Price vs. Volume).

### B. The Probabilistic Layer (The "Writer")
Google Gemini 2.5 Flash is employed strictly for **Narrative Synthesis**.
* **Context Injection:** We do not upload raw data. Instead, we inject a structured JSON payload of pre-computed insights (the "Ground Truth Metrics") into the system prompt.
* **Constraint:** The model is explicitly forbidden from performing arithmetic, restricting it to interpreting the provided facts.

### C. The Visualisation Layer
Three critical strategic charts are generated programmatically:
1.  **Sales Trend:** Identifying temporal patterns.
2.  **Revenue by Model:** Highlighting product mix performance.
3.  **Regional Distribution:** Pinpointing key market drivers.

## 3. Quality Assurance & Evaluation
To demonstrate production readiness, the pipeline includes an automated **Evaluation Framework**.

Every generated report is scored against a rigorous rubric before delivery:
* **Structural Integrity:** Checks for mandatory headers (e.g., "Executive Summary", "Recommendations").
* **Data Grounding:** Verifies that the report explicitly cites the Python-calculated top models and regions.
* **Completeness:** Ensures a minimum word count and the presence of all required figures.

## 4. Business Impact
* **Reliability:** Zero hallucination risk for key financial metrics.
* **Efficiency:** Reduces reporting time from hours to seconds.
* **Reproducibility:** Dockerised environment ensures consistent outputs across different infrastructure.
* **Scalability:** The modular codebase allows for easy adaptation to other datasets (e.g., Mercedes, Audi) or changing LLM providers.

## 5. Conclusion
The Metric Synthesis Engine demonstrates that GenAI can be safely integrated into critical business workflows when orchestrated correctly. By decoupling *calculation* from *communication*, we achieve a reporting tool that is both mathematically sound and strategically articulate.