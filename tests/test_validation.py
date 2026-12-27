
import pandas as pd
from src.validation import (
    unique_ids,
    no_missing,
    non_negative,
    valid_dates,
    valid_outcomes,
    different_teams,
    valid_goal_minutes,
    valid_scores,
    no_duplicate_matches,
    no_duplicate_goals
)

def test_unique_ids():
    df = pd.DataFrame({"id": [1, 2, 3]})
    assert unique_ids(df, "id")

def test_duplicate_ids():
    df = pd.DataFrame({"id": [1, 1]})
    assert not unique_ids(df, "id")

def test_no_missing():
    df = pd.DataFrame({"a": [1, 2], "b": [3, 4]})
    assert no_missing(df, ["a", "b"])

def test_missing_values():
    df = pd.DataFrame({"a": [1, None]})
    assert not no_missing(df, ["a"])

def test_non_negative():
    df = pd.DataFrame({"score": [0, 2, 3]})
    assert non_negative(df, ["score"])

def test_negative_values():
    df = pd.DataFrame({"score": [1, -2]})
    assert not non_negative(df, ["score"])

def test_valid_dates():
    df = pd.DataFrame({"date": ["2024-01-01", "2024-02-01"]})
    assert valid_dates(df, "date")

def test_invalid_dates():
    df = pd.DataFrame({"date": ["not-a-date"]})
    assert not valid_dates(df, "date")

def test_valid_outcomes():
    df = pd.DataFrame({"outcome": ["Home Win", "Draw"]})
    assert valid_outcomes(df, "outcome")

def test_invalid_outcomes():
    df = pd.DataFrame({"outcome": ["Unknown"]})
    assert not valid_outcomes(df, "outcome")

def test_different_teams():
    df = pd.DataFrame({"home_team_id": [1], "away_team_id": [2]})
    assert different_teams(df)

def test_same_teams():
    df = pd.DataFrame({"home_team_id": [1], "away_team_id": [1]})
    assert not different_teams(df)

def test_valid_goal_minutes():
    df = pd.DataFrame({"goal_minute": [10, 45, 90]})
    assert valid_goal_minutes(df)

def test_invalid_goal_minutes():
    df = pd.DataFrame({"goal_minute": [10, -5]})
    assert not valid_goal_minutes(df)

def test_valid_scores():
    df = pd.DataFrame({"home_score": [1], "away_score": [2]})
    assert valid_scores(df)

def test_duplicate_match_check():
    df = pd.DataFrame({"match_id": [1, 2]})
    assert no_duplicate_matches(df)

def test_duplicate_goal_check():
    df = pd.DataFrame({"goal_id": [1, 2]})
    assert no_duplicate_goals(df)
