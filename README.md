# Metric Synthesis Engine

## Overview

The Metric Synthesis Engine is an automated business intelligence workflow designed to generate cohesive strategic reports from structured datasets. This project serves as a technical prototype demonstrating a **hybrid architecture** for Generative AI applications, specifically addressing the challenge of numerical accuracy in Large Language Models (LLMs).

By decoupling deterministic statistical analysis (performed via Python) from narrative synthesis (performed via Google Gemini), the system ensures that financial metrics remain mathematically rigorous whilst leveraging the semantic reasoning capabilities of GenAI for qualitative interpretation.

## Architecture

The system operates on a four-stage pipeline designed to eliminate the "hallucination" of quantitative data:

1.  **Data Ingestion & Validation:**
    * Raw CSV data is loaded and validated for schema consistency.
    * The `src/data_loader.py` module ensures correct data typing before processing.

2.  **Deterministic Analysis (The "Source of Truth"):**
    * Statistical aggregation, correlation analysis, and trend computation are executed purely in Python using the Pandas library (`src/analysis.py`).
    * Hard metrics (e.g., Total Revenue, Year-over-Year Growth, Top Performing Regions) are computed and stored as a structured dictionary.

3.  **Visualisation:**
    * The `src/visualization.py` module generates static PNG assets using Matplotlib.
    * These figures are saved to the file system to be referenced within the final Markdown report.

4.  **Grounded Narrative Generation:**
    * The `src/report_generator.py` module constructs a system prompt containing the pre-computed metrics and insights.
    * The LLM (Gemini 2.5 Flash) is strictly instructed to act as a synthesiser, interpreting the provided metrics without performing arithmetic operations.

## Repository Structure

```text
Metric-synthesis-engine/
│
├── data/                  # Input datasets (e.g., bmw_sales.csv)
├── reports/               # Output directory
│   ├── final_report.md    # Generated analysis
│   ├── pipeline.log       # Execution logs
│   └── figures/           # Generated PNG charts
├── src/                   # Source code modules
│   ├── __init__.py
│   ├── analysis.py        # Statistical logic and aggregation
│   ├── data_loader.py     # Data ingestion
│   ├── evaluator.py       # Quality assurance logic
│   ├── llm_client.py      # Gemini API wrapper
│   ├── prompts.py         # Prompt engineering templates
│   ├── report_generator.py# LLM orchestration
│   └── visualization.py   # Plot generation
├── main.py                # Pipeline entry point
├── Dockerfile             # Container configuration
├── requirements.txt       # Project dependencies
├── .env.example           # Environment variable template
├── executive_summary.md   # Project summary and design documentation
└── README.md              # Project documentation
```

## Installation

### Prerequisites

* Python 3.10 or higher
* [Google AI Studio API Key](https://aistudio.google.com/app/apikey)
* Docker (Optional, for containerised execution)

### Steps
1.  **Clone and Configure**
    Start by cloning the repository and navigating into the project directory:
    ```bash
    git clone https://github.com/penghor315/metric-synthesis-engine.git
    cd metric-synthesis-engine
    ```

2.  **Environment Setup**
    It is recommended to use a virtual environment to manage dependencies:
    
    **Mac / Linux:**
    ```bash
    python -m venv .venv
    source .venv/bin/activate
    ```

    **Windows:**
    ```bash
    python -m venv .venv
    .venv\Scripts\activate
    ```

3.  **Install dependencies**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Credentials**
    Create a `.env` file to store your API key.

    **Mac / Linux:**
    ```bash
    # Copy the example template
    cp .env.example .env
    ```

    **Windows:**
    ```cmd
    copy .env.example .env
    ```
    


    Open `.env` in your text editor and add your API key:
    ```text
    GEMINI_API_KEY=your_api_key_here
    ```

## Usage
You can run the pipeline locally via Python or using Docker for an isolated environment.

### Method A: Local Python Execution

To execute the full ETL and reporting pipeline:

```bash
python main.py
```
### Outputs:
1. Logs are written to reports/pipeline.log.
2. Generated charts are saved to reports/figures/.
3. The final cohesive report is generated at reports/final_report.md.
4. An evaluation score (0.0 - 1.0) is printed to the console.

### Method B: Docker Execution

For a reproducible, isolated environment:

1.  **Build the image:**
    ```bash
    docker build -t metric-engine .
    ```

2.  **Run the container:**
    Mount the local `reports` directory to persist the output.
    
    **Mac / Linux:**
    ```bash
    docker run --env-file .env -v "$(pwd)/reports:/app/reports" metric-engine
    ```

    **Windows (PowerShell):**
    ```powershell
    docker run --env-file .env -v "${PWD}/reports:/app/reports" metric-engine
    ```

    **Windows (Command Prompt):**
    ```cmd
    docker run --env-file .env -v "%cd%/reports:/app/reports" metric-engine
    ```

## Evaluation Framework

To ensure the quality and reliability of the generated content, the system includes a deterministic evaluator (`src/evaluator.py`). This module assesses the final report against the following criteria:

* **Structural Integrity:** Verifies the presence of mandatory sections (e.g., Executive Summary, Recommendations).
* **Data Grounding:** Checks that specific, calculated insights (e.g., the exact top-performing model identified by Python) appear in the text.
* **Completeness:** Ensures the report meets minimum length requirements and correctly references generated figures.

A quality score (0.00 to 1.00) is logged at the end of every execution.

## License

This project is intended for internal evaluation and development purposes.