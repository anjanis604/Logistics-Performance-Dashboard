import sqlite3
import pandas as pd
from pathlib import Path

def run_logistics_kpi(db_path: str, out_path: str):
    """Run KPI queries on logistics database and save results."""
    db_path = Path(db_path)
    out_path = Path(out_path)

    if not db_path.exists():
        raise FileNotFoundError(f"Database file not found: {db_path}")

    query = """
    SELECT 
        ROUND(AVG(COALESCE(l.Cost, 0)), 2) AS avg_cost,
        ROUND(AVG(CASE WHEN UPPER(l.OnTime) = 'YES' THEN 1 ELSE 0 END) * 100, 2) AS on_time_rate_percent
    FROM logistics l;
    """

    with sqlite3.connect(db_path) as conn:
        df = pd.read_sql_query(query, conn)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False)
    print(f"KPI results saved to {out_path}")


if __name__ == "__main__":
    # Example usage with SQLite database 'logistics.db'
    run_logistics_kpi("../Data/logistics.db", "../Screenshots/logistics_kpi.csv")
