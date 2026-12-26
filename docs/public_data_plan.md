# Public data ingestion plan

The repository's committed CSV is synthetic sample data so the pipeline can be demonstrated without credentials or redistribution issues. For a portfolio version, replace it with data obtained through an approved source and keep the raw license/terms in this document.

The NASCAR Feed API exposes race results, schedules, driver/team information, and related statistics through its Swagger documentation: <https://feed.nascar.com/swagger/ui/index>. Access and permitted use should be confirmed before automated collection. The NASCAR results-feed ecosystem also documents weekend-feed JSON endpoints, but those feeds may have usage restrictions; do not bulk-download or republish data without permission.

Recommended implementation steps:

1. Request or confirm permitted API access.
2. Save the exact endpoint, retrieval timestamp, and terms in a source manifest.
3. Map the source fields to the project's canonical schema.
4. Run the same quality checks before loading the warehouse.
5. Keep credentials in environment variables, never in GitHub.

The dashboard and SQL model are intentionally source-agnostic, so only the extractor and field-mapping layer need to change.

