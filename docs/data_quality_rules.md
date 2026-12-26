# Data-quality rules

The pipeline fails fast when any of these checks fails:

1. All required columns must be present.
2. A driver may appear only once per race.
3. Race ID, driver ID, and race date may not be null.
4. Starting and finish positions must be between 1 and 100.
5. Points, pit-stop counts, pit-stop duration, and caution laps cannot be negative.
6. Caution laps cannot exceed scheduled laps.
7. Every race date must parse as a valid date.

The JSON report is designed to be published as a pipeline quality artifact and monitored by an orchestrator in production.

