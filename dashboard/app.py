
import os
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st
from sqlalchemy import create_engine, text

st.set_page_config(
    page_title="Bundesliga Match Intelligence",
    page_icon="⚽",
    layout="wide"
)

st.title("⚽ Bundesliga Match Intelligence")
st.caption("Explore matches, team performance, Elo ratings and season simulations.")

database_url = os.getenv("DATABASE_URL")

if not database_url:
    st.error("DATABASE_URL is not configured.")
    st.stop()

@st.cache_resource
def get_engine():
    return create_engine(database_url)

engine = get_engine()

@st.cache_data(ttl=300)
def load_matches():
    return pd.read_sql("SELECT * FROM fact_match", engine)

@st.cache_data(ttl=300)
def load_simulations():
    return pd.read_sql("SELECT * FROM sim_results", engine)

@st.cache_data(ttl=300)
def load_quality():
    return pd.read_sql("SELECT * FROM dq_results", engine)

matches = load_matches()

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Match Explorer",
        "Outcome Analysis",
        "Season Simulation",
        "Data Health"
    ]
)

if page == "Overview":
    st.header("Competition Overview")

    c1, c2, c3 = st.columns(3)
    c1.metric("Total Matches", f"{len(matches):,}")
    c2.metric("Teams", matches["home_team_id"].nunique())
    c3.metric("Seasons", matches["season"].nunique())

    outcomes = matches["outcome"].value_counts().reset_index()
    outcomes.columns = ["Outcome", "Matches"]

    fig = px.pie(
        outcomes,
        names="Outcome",
        values="Matches",
        title="Match Outcomes"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Recent Matches")
    st.dataframe(
        matches.sort_values("match_date", ascending=False).head(20),
        use_container_width=True
    )

elif page == "Match Explorer":
    st.header("Match Explorer")

    seasons = sorted(matches["season"].dropna().unique())
    selected_season = st.selectbox("Select Season", seasons)

    filtered = matches[matches["season"] == selected_season]

    team_options = sorted(
        set(filtered["home_team"].dropna()) |
        set(filtered["away_team"].dropna())
    )

    selected_team = st.selectbox(
        "Filter by Team",
        ["All Teams"] + team_options
    )

    if selected_team != "All Teams":
        filtered = filtered[
            (filtered["home_team"] == selected_team) |
            (filtered["away_team"] == selected_team)
        ]

    st.write(f"Matches found: {len(filtered):,}")
    st.dataframe(filtered, use_container_width=True)

elif page == "Outcome Analysis":
    st.header("Match Outcome Analysis")

    outcome_counts = (
        matches.groupby(["season", "outcome"])
        .size()
        .reset_index(name="matches")
    )

    fig = px.bar(
        outcome_counts,
        x="season",
        y="matches",
        color="outcome",
        barmode="group",
        title="Match Outcomes by Season"
    )
    st.plotly_chart(fig, use_container_width=True)

    goal_data = matches.copy()
    goal_data["total_goals"] = (
        goal_data["home_score"] + goal_data["away_score"]
    )

    fig = px.histogram(
        goal_data,
        x="total_goals",
        title="Distribution of Goals per Match"
    )
    st.plotly_chart(fig, use_container_width=True)

elif page == "Season Simulation":
    st.header("Monte Carlo Season Simulation")

    try:
        sim = load_simulations()

        if "title_probability" in sim.columns:
            sim = sim.sort_values("title_probability", ascending=False)

            fig = px.bar(
                sim,
                x="team_name",
                y="title_probability",
                title="Title Probability by Team"
            )
            st.plotly_chart(fig, use_container_width=True)

        st.dataframe(sim, use_container_width=True)

    except Exception as exc:
        st.error(f"Could not load simulation results: {exc}")

elif page == "Data Health":
    st.header("Data Quality Monitoring")

    try:
        quality = load_quality()
        st.dataframe(quality, use_container_width=True)

        if "status" in quality.columns:
            passed = (quality["status"] == "PASS").sum()
            failed = (quality["status"] == "FAIL").sum()

            c1, c2 = st.columns(2)
            c1.metric("Passed Checks", int(passed))
            c2.metric("Failed Checks", int(failed))

    except Exception as exc:
        st.error(f"Could not load data-quality results: {exc}")
