# Bundesliga Match Intelligence

## Project Overview
A football analytics project using OpenLigaDB data to study Bundesliga
match outcomes, team performance, Elo ratings, and season simulations.

## Technologies
- Python
- Jupyter Notebook
- PostgreSQL
- SQL
- Pandas and NumPy
- Scikit-learn
- Matplotlib and Plotly
- Streamlit
- Pytest

## Key Features
1. Bundesliga match-data extraction and processing.
2. PostgreSQL relational database.
3. Match and goal analysis using SQL.
4. Elo rating system for team strength.
5. Machine-learning match outcome prediction.
6. Monte Carlo season simulation.
7. Data-quality checks and ETL logging.
8. Streamlit analytics dashboard.
9. Automated validation tests.

## Project Structure
- data/: raw and processed datasets
- src/: Python source modules
- sql/: SQL analysis queries
- models/: trained model files
- dashboard/: Streamlit application
- tests/: automated tests
- reports/: charts, results, and reports

## Database
Database name: bundesliga_db

Main tables:
- dim_league
- dim_team
- dim_venue
- fact_match
- fact_goal
- elo_rating
- sim_results
- dq_results
- etl_run_log

## Run the Pipeline
Set DATABASE_URL using your local PostgreSQL credentials.

Then run:
python -m src.pipeline

## Run the Dashboard
streamlit run dashboard/app.py

## Run Tests
python -m pytest tests -v

## Important
Do not commit your .env file, passwords, or private credentials.
