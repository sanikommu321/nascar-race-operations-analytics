import pandas as pd

from src.pipeline import create_summary, transform
from src.quality import validate_results


def sample_df():
    return pd.DataFrame([{
        "race_id": "R1", "race_date": "2024-01-01", "track": "Test Track",
        "surface_code": "P", "driver_name": "A", "team": "Team A", "car_number": "1",
        "starting_position": 10, "finish_position": 4, "laps_completed": 100,
        "running_status": "running", "laps_led": 10, "points": 40, "season": 2024,
        "race_number": 1, "source_url": "https://example.com/race",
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
    assert bool(result.loc[0, "did_not_finish"]) is False


def test_summary_contains_business_metrics():
    summary = create_summary(transform(sample_df()))
    assert summary.empty

    repeated = pd.concat([sample_df().assign(race_id=f"R{i}") for i in range(10)], ignore_index=True)
    summary = create_summary(transform(repeated), min_races=10)
    assert summary.loc[0, "races"] == 10
    assert summary.loc[0, "top_five_rate"] == 1.0
    assert summary.loc[0, "average_position_change"] == 6.0

