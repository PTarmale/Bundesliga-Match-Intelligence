
import pandas as pd

def unique_ids(df, column):
    return df[column].notna().all() and df[column].is_unique

def no_missing(df, columns):
    return df[columns].notna().all().all()

def non_negative(df, columns):
    return (df[columns] >= 0).all().all()

def valid_dates(df, column):
    return pd.to_datetime(df[column], errors="coerce").notna().all()

def valid_outcomes(df, column):
    return df[column].isin(["Home Win", "Away Win", "Draw"]).all()

def goals_reference_matches(goals, matches):
    return goals["match_id"].isin(matches["match_id"]).all()

def different_teams(df):
    return (df["home_team_id"] != df["away_team_id"]).all()

def valid_goal_minutes(df):
    minutes = pd.to_numeric(df["goal_minute"], errors="coerce")
    return minutes.notna().all() and (minutes >= 0).all()

def valid_scores(df):
    scores = df[["home_score", "away_score"]]
    return bool(
        scores.notna().all().all()
        and (scores >= 0).all().all()
    )

def valid_team_ids(matches, teams):
    ids = set(teams["team_id"])
    return (
        matches["home_team_id"].isin(ids).all()
        and matches["away_team_id"].isin(ids).all()
    )

def no_duplicate_matches(df):
    return df["match_id"].is_unique

def no_duplicate_goals(df):
    return df["goal_id"].is_unique
