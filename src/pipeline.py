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
    """Extract the curated public Cup Series CSV."""
    return pd.read_csv(path, dtype={"car_number": str})


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """Clean types and add analytical metrics."""
    clean = df.copy()
    clean["race_date"] = pd.to_datetime(clean["race_date"], errors="coerce")
    numeric_columns = ["starting_position", "finish_position", "laps_completed", "laps_led", "points", "season", "race_number"]
    for column in numeric_columns:
        clean[column] = pd.to_numeric(clean[column], errors="coerce")
    clean["position_change"] = clean["starting_position"] - clean["finish_position"]
    clean["did_not_finish"] = clean["running_status"].str.lower().ne("running")
    return clean


def create_summary(df: pd.DataFrame, min_races: int = 10) -> pd.DataFrame:
    """Create a Tableau-ready driver/team summary with a minimum sample size."""
    summary = (
        df.groupby(["driver_name", "team"], as_index=False)
        .agg(
            races=("race_id", "nunique"),
            average_finish=("finish_position", "mean"),
            top_five_rate=("finish_position", lambda s: (s <= 5).mean()),
            average_position_change=("position_change", "mean"),
            average_laps_led=("laps_led", "mean"),
            dnf_rate=("did_not_finish", "mean"),
        )
    )
    summary = summary[summary["races"] >= min_races].copy()
    for column in ["average_finish", "top_five_rate", "average_position_change", "average_laps_led", "dnf_rate"]:
        summary[column] = summary[column].round(4)
    return summary.sort_values(["top_five_rate", "average_finish"], ascending=[False, True])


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

