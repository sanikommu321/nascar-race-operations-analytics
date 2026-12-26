# Public data ingestion plan

The repository's committed CSV is a curated subset of real NASCAR Cup Series results for 2023 and 2024. It is sourced from the public `NASCAR-data` GitHub repository, which publishes a larger race-results CSV with driver, team, finish, start, laps, status, points, track, and season fields.

The NASCAR Feed API exposes race results, schedules, driver/team information, and related statistics through its Swagger documentation: <https://feed.nascar.com/swagger/ui/index>. Access and permitted use should be confirmed before automated collection. The NASCAR results-feed ecosystem also documents weekend-feed JSON endpoints, but those feeds may have usage restrictions; do not bulk-download or republish data without permission.

Source used for the committed subset:

- Dataset repository: https://github.com/Neil-Paine-1/NASCAR-data
- Raw CSV: https://raw.githubusercontent.com/Neil-Paine-1/NASCAR-data/main/nascar-race-data.csv
- Curated scope: NASCAR Cup Series rows where `Season` is 2023 or 2024

Recommended refresh steps:

1. Request or confirm permitted API access.
2. Save the exact endpoint, retrieval timestamp, and terms in a source manifest.
3. Map the source fields to the project's canonical schema.
4. Run the same quality checks before loading the warehouse.
5. Keep credentials in environment variables, never in GitHub.

The dashboard and SQL model are intentionally source-agnostic, so only the extractor and field-mapping layer need to change. The original synthetic sample is no longer used in the committed dataset.

