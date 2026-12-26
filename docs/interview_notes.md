# NASCAR interview notes

## 60-second project explanation

I built a race-operations analytics pipeline using 2,676 real NASCAR Cup Series driver-race results from 2023 and 2024. It validates business-critical fields, derives metrics such as position change and DNF rate, and produces a driver/team summary for dashboarding. The code is separated into extract, transform, quality, and reporting steps so the source can be refreshed without changing the warehouse model.

## Likely questions

### How did you ensure data quality?

I used fail-fast checks for required columns, duplicate race/driver keys, null business keys, invalid positions, negative metrics, impossible lap totals, and unparseable dates. The pipeline emits a JSON quality report that could be monitored by Airflow.

### Why use a star schema?

Race results are the measurable event at the grain of one driver per race. Driver, team, track, and date dimensions keep descriptive attributes reusable and make dashboard queries easier to maintain.

### How would you productionize it?

I would land raw API responses in S3, retain retrieval metadata, load curated tables into Snowflake, orchestrate the workflow with Airflow, add observability and retry policies, and publish Tableau with a governed refresh schedule.

### What data did you use?

The committed subset comes from the public `NASCAR-data` GitHub repository and covers Cup Series driver-race results from the 2023 and 2024 seasons. I documented the source URL, field mapping, and refresh scope in `docs/public_data_plan.md`.

