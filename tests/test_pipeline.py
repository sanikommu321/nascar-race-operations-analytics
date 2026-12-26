import pandas as pd

from src.pipeline import create_summary, transform
from src.quality import validate_results


def sample_df():
    return pd.DataFrame([{
        "race_id": "R1", "race_date": "2024-01-01", "track": "Test Track",
        "track_type": "Short Track", "driver_id": "D1", "driver_name": "A",
        "team": "Team A", "starting_position": 10, "finish_position": 4,
        "points": 40, "pit_stop_count": 3, "avg_pit_stop_seconds": 11.2,
        "cautions_laps": 10, "scheduled_laps": 100,
    }])


def test_quality_report_passes_valid_data():
    report = validate_results(sample_df())
    assert report["passed"] is True
    assert report["failed_checks"] == []


def test_quality_report_catches_duplicate_driver_race():
    report = validate_results(pd.concat([sample_df(), sample_df()], ignore_index=True))
    assert "no_duplicate_race_driver" in report["failed_checks"]


def test_transform_adds_operational_metrics():
    result = transform(sample_df())
    assert result.loc[0, "position_change"] == 6
    assert bool(result.loc[0, "operational_alert"]) is False


def test_summary_contains_business_metrics():
    summary = create_summary(transform(sample_df()))
    assert summary.loc[0, "total_points"] == 40
    assert summary.loc[0, "top_five_rate"] == 1.0

