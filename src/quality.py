"""Reusable data-quality rules for the race-results pipeline."""

from __future__ import annotations

import pandas as pd

REQUIRED_COLUMNS = {
    "race_id", "race_date", "track", "surface_code", "driver_name", "team",
    "car_number", "starting_position", "finish_position", "laps_completed",
    "running_status", "laps_led", "points", "season", "race_number", "source_url",
}


def validate_results(df: pd.DataFrame) -> dict:
    """Return a JSON-serializable quality report without mutating the input."""
    checks = {
        "required_columns_present": REQUIRED_COLUMNS.issubset(df.columns),
        "no_duplicate_race_driver": not df.duplicated(["race_id", "driver_name"]).any(),
        "non_null_business_keys": not df[["race_id", "driver_name", "race_date"]].isna().any().any(),
        "valid_positions": bool(
            df["starting_position"].between(1, 100).all()
            and df["finish_position"].between(1, 100).all()
        ),
        "non_negative_metrics": bool(
            (df[["points", "laps_completed", "laps_led"]] >= 0).all().all()
        ),
        "laps_led_within_completed": bool((df["laps_led"] <= df["laps_completed"]).all()),
        "date_parseable": not pd.to_datetime(df["race_date"], errors="coerce").isna().any(),
    }
    failures = [name for name, passed in checks.items() if not passed]
    return {"row_count": int(len(df)), "quality_checks": checks, "failed_checks": failures, "passed": not failures}

