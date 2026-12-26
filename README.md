# NASCAR Race Operations Analytics

A portfolio-ready data pipeline for analyzing race performance and operational efficiency. It demonstrates Python analysis and automation, SQL modeling, ETL, data-quality validation, documentation, Git/GitHub workflow, and dashboard-ready outputs.

## Business question

Which teams and drivers are performing consistently, where are operational anomalies appearing, and which race conditions are associated with better outcomes?

## Pipeline

```text
sample CSV/API input -> Python validation -> cleaned CSV -> SQL warehouse model -> reporting views -> Tableau
                                      \\-> quality report
```

The project runs locally with the included sample data. The extractor is separated from transformation logic so an approved real API can be added later without changing the analytical model.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m src.pipeline
pytest -q
```

Or run `make check` to compile the Python modules and execute the test suite.

Outputs are written to `outputs/`: `clean_race_results.csv`, `data_quality_report.json`, and `race_operations_summary.csv`.

## Dashboard preview

Open `dashboard/index.html` in a browser for a self-contained dashboard preview. It uses the same metrics as the Tableau-ready output and is included so the repository has a visible product artifact even before a Tableau workbook is published.

## Tableau dashboard

Connect Tableau to `outputs/race_operations_summary.csv` and create performance overview, operational efficiency, trend, and data-health views. Use the dashboard to identify consistent performers, unusually long pit stops, and track-level operational trends.

## Data model

The warehouse follows a simple star schema: `fact_race_results` at one row per driver per race, supported by `dim_driver`, `dim_team`, `dim_track`, and `dim_date`.

## Production extension

For production, replace the sample extractor with an approved sports-data API, store raw responses in S3, load curated tables into Snowflake, schedule the DAG with Airflow, and publish Tableau with governed refresh. No credentials are included.

See `docs/public_data_plan.md` for the official NASCAR Feed API documentation and a responsible ingestion plan.

GitHub Actions runs the pipeline and tests on every push and pull request across Python 3.10, 3.11, and 3.12.

## Resume-ready description

> Built a Python and SQL race-operations analytics pipeline that validates multi-source race data, applies quality rules, models results in a star schema, and produces Tableau-ready performance and operational reporting outputs.

