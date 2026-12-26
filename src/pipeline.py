"""Local ETL pipeline for race operations analytics."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from src.quality import validate_results

ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "data" / "raw" / "race_results.csv"
OUTPUT_DIR = ROOT / "outputs"


def extract(path: Path = RAW_PATH) -> pd.DataFrame:
    """Extract source data; replace this with an API client in production."""
    return pd.read_csv(path)


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """Clean types and add analytical metrics."""
    clean = df.copy()
    clean["race_date"] = pd.to_datetime(clean["race_date"], errors="coerce")
    numeric_columns = [
        "starting_position", "finish_position", "points", "pit_stop_count",
        "avg_pit_stop_seconds", "cautions_laps", "scheduled_laps",
    ]
    for column in numeric_columns:
        clean[column] = pd.to_numeric(clean[column], errors="coerce")
    clean["position_change"] = clean["starting_position"] - clean["finish_position"]
    clean["caution_rate"] = (clean["cautions_laps"] / clean["scheduled_laps"]).round(4)
    clean["operational_alert"] = clean["avg_pit_stop_seconds"] >= 15
    return clean


def create_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Create a Tableau-ready driver/team summary."""
    summary = (
        df.groupby(["driver_id", "driver_name", "team"], as_index=False)
        .agg(
            races=("race_id", "nunique"),
            total_points=("points", "sum"),
            average_finish=("finish_position", "mean"),
            top_five_rate=("finish_position", lambda s: (s <= 5).mean()),
            average_pit_stop_seconds=("avg_pit_stop_seconds", "mean"),
            average_caution_rate=("caution_rate", "mean"),
            operational_alerts=("operational_alert", "sum"),
        )
    )
    for column in ["average_finish", "top_five_rate", "average_pit_stop_seconds", "average_caution_rate"]:
        summary[column] = summary[column].round(4)
    return summary.sort_values(["total_points", "average_finish"], ascending=[False, True])


def run() -> dict:
    OUTPUT_DIR.mkdir(exist_ok=True)
    raw = extract()
    report = validate_results(raw)
    if not report["passed"]:
        raise ValueError(f"Data-quality checks failed: {report['failed_checks']}")
    clean = transform(raw)
    create_summary(clean).to_csv(OUTPUT_DIR / "race_operations_summary.csv", index=False)
    clean.to_csv(OUTPUT_DIR / "clean_race_results.csv", index=False, date_format="%Y-%m-%d")
    report["transformed_row_count"] = int(len(clean))
    (OUTPUT_DIR / "data_quality_report.json").write_text(json.dumps(report, indent=2))
    return report


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))

