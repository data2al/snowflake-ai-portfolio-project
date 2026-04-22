# Snowflake AI Portfolio Project

This repository is a portfolio-ready demo that combines a Streamlit app, Snowflake SQL assets, synthetic sample-data generation, and a GitHub Pages landing page. The goal is to showcase analytics engineering, AI-assisted analysis, data quality, and governance patterns in one clean project.

## Project Structure

```text
snowflake-ai-portfolio-project/
├─ app/
│  ├─ Home.py
│  ├─ pages/
│  │  ├─ 1_KPI_Dashboard.py
│  │  ├─ 2_AI_Analyst.py
│  │  ├─ 3_Data_Quality.py
│  │  └─ 4_Admin_Security.py
│  ├─ components/
│  │  └─ ui.py
│  └─ utils/
│     ├─ config.py
│     └─ demo_data.py
├─ sql/
├─ data/
│  └─ sample_data_generators/
├─ docs/
├─ .streamlit/
├─ requirements.txt
├─ README.md
└─ github-pages-site/
   └─ index.html
```

## Quick Start

1. Create and activate a Python virtual environment.
2. Install dependencies with `pip install -r requirements.txt`.
3. Run the app with `streamlit run app/Home.py`.
4. Generate sample CSVs with `python data/sample_data_generators/generate_sample_data.py`.

## App Story

- `Home.py` introduces the portfolio and the intended demo flow.
- `1_KPI_Dashboard.py` presents executive metrics and performance visuals.
- `2_AI_Analyst.py` simulates a Cortex-style natural-language analyst experience.
- `3_Data_Quality.py` shows observability, freshness, and validation patterns.
- `4_Admin_Security.py` rounds out the story with governance and monitoring.

## SQL Story

- `01` creates foundational databases, schemas, warehouses, and roles.
- `02` defines landing and curated tables.
- `03` sets up stages, file formats, and ingestion pipes.
- `04` adds streams, tasks, and a dynamic table example.
- `05` exposes mart-layer views for analytics use cases.
- `06` demonstrates masking and row access policy patterns.
- `07` shows a Cortex-style setup pattern for AI summarization.
- `08` includes operational monitoring queries.

## GitHub Pages

The `github-pages-site/index.html` file is a standalone public-facing teaser page for recruiters, hiring managers, or collaborators who want a fast overview before opening the app or codebase.
