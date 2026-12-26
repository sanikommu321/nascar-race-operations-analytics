# NASCAR interview notes

## 60-second project explanation

I built a race-operations analytics pipeline that extracts race results, validates business-critical fields, derives operational metrics such as position change and caution rate, and produces a driver/team summary for dashboarding. The code is separated into extract, transform, quality, and reporting steps so the sample CSV can later be replaced by an approved API source without changing the warehouse model.

## Likely questions

### How did you ensure data quality?

I used fail-fast checks for required columns, duplicate race/driver keys, null business keys, invalid positions, negative metrics, impossible caution totals, and unparseable dates. The pipeline emits a JSON quality report that could be monitored by Airflow.

### Why use a star schema?

Race results are the measurable event at the grain of one driver per race. Driver, team, track, and date dimensions keep descriptive attributes reusable and make dashboard queries easier to maintain.

### How would you productionize it?

I would land raw API responses in S3, retain retrieval metadata, load curated tables into Snowflake, orchestrate the workflow with Airflow, add observability and retry policies, and publish Tableau with a governed refresh schedule.

### What is synthetic data here?

The committed CSV is synthetic so the repository can be run without credentials or data-redistribution risk. The public-data plan identifies NASCAR's Feed API as the next approved source and keeps source-specific extraction separate from the analytical layer.

