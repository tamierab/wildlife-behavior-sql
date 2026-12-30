import csv
import sqlite3
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
DB_PATH = ROOT / "data" / "wildlife.db"
CSV_PATH = ROOT / "data" / "sample.csv"
SCHEMA_PATH = ROOT / "sql" / "01_schema.sql"
QUERIES_PATH = ROOT / "sql" / "02_behavior_metrics.sql"
def main() -> None:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    try:
        schema_sql = SCHEMA_PATH.read_text(encoding="utf-8")
        conn.executescript(schema_sql)
        conn.execute("DELETE FROM wildlife_observations;")

        with CSV_PATH.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            rows = [
                (
                    int(r["observation_id"]),
                    r["species"],
                    r["observed_at"],
                    float(r["latitude"]) if r["latitude"] else None,
                    float(r["longitude"]) if r["longitude"] else None,
                    r["habitat"] or None,
                    r["behavior"] or None,
                    float(r["temp_c"]) if r["temp_c"] else None,
                )
                for r in reader
            ]

        conn.executemany(
            """
            INSERT INTO wildlife_observations (
                observation_id, species, observed_at, latitude,
                longitude, habitat, behavior, temp_c
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?);
            """,
            rows,
        )
        conn.commit()
        print(f"Loaded {len(rows)} rows into {DB_PATH.relative_to(ROOT)}\n")

        queries_sql = QUERIES_PATH.read_text(encoding="utf-8")
        statements = [s.strip() for s in queries_sql.split(";") if s.strip()]

        for idx, stmt in enumerate(statements, start=1):
            cur = conn.execute(stmt)
            cols = [d[0] for d in cur.description]
            results = cur.fetchall()

            print(f"--- Query {idx} ---")
            print(" | ".join(cols))
            for row in results:
                print(" | ".join(str(v) for v in row))
            print()
    finally:
        conn.close()


if __name__ == "__main__":
    main()
