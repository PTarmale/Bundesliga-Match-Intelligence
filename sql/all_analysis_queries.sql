
-- Bundesliga Match Intelligence
-- Consolidated SQL analysis queries

-- 1. Total matches by season
SELECT season, COUNT(*) AS total_matches
FROM fact_match
GROUP BY season
ORDER BY season;

-- 2. Match outcomes
SELECT outcome, COUNT(*) AS total_matches
FROM fact_match
GROUP BY outcome
ORDER BY total_matches DESC;

-- 3. Outcome percentages
SELECT
    outcome,
    COUNT(*) AS matches,
    ROUND(100.0 * COUNT(*) / SUM(COUNT(*)) OVER (), 2) AS percentage
FROM fact_match
GROUP BY outcome;

-- 4. Average goals per match
SELECT
    league_code,
    ROUND(AVG(home_score + away_score), 2) AS average_goals
FROM fact_match
GROUP BY league_code;

-- 5. Home advantage by season
SELECT
    season,
    COUNT(*) FILTER (WHERE outcome = 'Home Win') AS home_wins,
    COUNT(*) FILTER (WHERE outcome = 'Draw') AS draws,
    COUNT(*) FILTER (WHERE outcome = 'Away Win') AS away_wins
FROM fact_match
GROUP BY season
ORDER BY season;

-- 6. Highest-scoring matches
SELECT
    match_id, match_date, home_team, away_team,
    home_score, away_score,
    home_score + away_score AS total_goals
FROM fact_match
ORDER BY total_goals DESC
LIMIT 20;

-- 7. Teams with most home wins
SELECT home_team, COUNT(*) AS home_wins
FROM fact_match
WHERE outcome = 'Home Win'
GROUP BY home_team
ORDER BY home_wins DESC
LIMIT 10;

-- 8. Teams with most away wins
SELECT away_team, COUNT(*) AS away_wins
FROM fact_match
WHERE outcome = 'Away Win'
GROUP BY away_team
ORDER BY away_wins DESC
LIMIT 10;

-- 9. Goal events by minute
SELECT goal_minute, COUNT(*) AS goals
FROM fact_goal
GROUP BY goal_minute
ORDER BY goal_minute;

-- 10. Goals by 15-minute interval
SELECT
    CASE
        WHEN goal_minute <= 15 THEN '00-15'
        WHEN goal_minute <= 30 THEN '16-30'
        WHEN goal_minute <= 45 THEN '31-45'
        WHEN goal_minute <= 60 THEN '46-60'
        WHEN goal_minute <= 75 THEN '61-75'
        ELSE '76+'
    END AS minute_interval,
    COUNT(*) AS total_goals
FROM fact_goal
GROUP BY minute_interval
ORDER BY minute_interval;

-- 11. Top goal scorers
SELECT scorer_name, COUNT(*) AS goals
FROM fact_goal
WHERE scorer_name IS NOT NULL
GROUP BY scorer_name
ORDER BY goals DESC
LIMIT 20;

-- 12. Matches by venue
SELECT venue_id, COUNT(*) AS matches
FROM fact_match
GROUP BY venue_id
ORDER BY matches DESC;

-- 13. Team match totals
SELECT team_name, COUNT(*) AS matches_played
FROM (
    SELECT home_team AS team_name FROM fact_match
    UNION ALL
    SELECT away_team AS team_name FROM fact_match
) t
GROUP BY team_name
ORDER BY matches_played DESC;

-- 14. Simulation results
SELECT *
FROM sim_results
ORDER BY title_probability DESC;

-- 15. Data quality results
SELECT status, COUNT(*) AS checks
FROM dq_results
GROUP BY status;

-- 16. ETL run history
SELECT *
FROM etl_run_log
ORDER BY run_time DESC;

-- 17. Elo rating records
SELECT COUNT(*) AS elo_records
FROM elo_rating;

-- 18. Query performance example
EXPLAIN ANALYZE
SELECT *
FROM fact_match
WHERE season = 2024;
