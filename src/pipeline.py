
import os
from datetime import datetime, timezone
from sqlalchemy import create_engine, text
import pandas as pd

def main():
    database_url = os.getenv("DATABASE_URL")

    if not database_url:
        raise RuntimeError("DATABASE_URL environment variable is missing.")

    engine = create_engine(database_url)

    required_tables = [
        "dim_league",
        "dim_team",
        "dim_venue",
        "fact_match",
        "fact_goal",
        "elo_rating"
    ]

    counts = {}

    with engine.connect() as conn:
        for table in required_tables:
            counts[table] = conn.execute(
                text(f'SELECT COUNT(*) FROM "{table}"')
            ).scalar()

    failed = sum(value == 0 for value in counts.values())

    dq = pd.DataFrame([
        {
            "check_name": f"{table} contains records",
            "status": "PASS" if count > 0 else "FAIL",
            "details": f"{count} rows"
        }
        for table, count in counts.items()
    ])

    dq["checked_at"] = datetime.now(timezone.utc)
    dq.to_sql("dq_results", engine, if_exists="append", index=False)

    log = pd.DataFrame([{
        "run_time": datetime.now(timezone.utc),
        "pipeline_name": "Bundesliga Match Intelligence",
        "run_status": "SUCCESS" if failed == 0 else "FAILED",
        "matches_processed": counts["fact_match"],
        "goals_processed": counts["fact_goal"],
        "quality_checks": len(dq),
        "failed_checks": failed
    }])

    log.to_sql("etl_run_log", engine, if_exists="append", index=False)

    print("Pipeline completed.")
    print(counts)

    if failed:
        raise RuntimeError("One or more required database tables are empty.")

if __name__ == "__main__":
    main()
