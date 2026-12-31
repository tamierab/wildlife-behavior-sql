# Wildlife Behavior SQL Analyzer
A reproducible, SQL-driven wildlife observation pipeline built with Python (`csv`, `sqlite3`, `pathlib`) and local SQLite. It takes raw sighting records from CSV, enforces a schema contract, reloads the local database idempotently, and prints behavioral summary metrics.

## What This Program Does
1. **Applies the schema (`sql/01_schema.sql`):** Creates the `wildlife_observations` table if it does not already exist.
2. **Resets & loads data (`src/run_local_sql.py`):** Clears existing rows (`DELETE` + `INSERT` via `executemany`) so re-runs stay idempotent without duplicate `observation_id` errors, converting empty CSV fields to `NULL`.
3. **Runs behavioral queries (`sql/02_behavior_metrics.sql`):** Executes SQL aggregations and prints pipe-separated result tables to the terminal.

## Project Structure
- `data/sample.csv` — Sample wildlife observation records (tracked in Git).
- `data/wildlife.db` — Local SQLite database generated on run (ignored via `.gitignore`).
- `sql/01_schema.sql` — Table DDL for `wildlife_observations`.
- `sql/02_behavior_metrics.sql` — Analytical `SELECT` queries for behavior metrics.
- `src/run_local_sql.py` — Automation script that initializes, loads, commits, and queries SQLite.
- `.gitignore` — Keeps local `.db`/journal files, caches, virtual environments, and IDE folders out of Git.

## Data Organization & Modeling Notes
- **Current layout:** Single-table observation store (`wildlife_observations`) with `observation_id` as the primary key and descriptive fields/dimensions (`species`, `observed_at`, `latitude`, `longitude`, `habitat`, `behavior`, `temp_c`) alongside metrics/measures (`temp_c` when aggregated).


## How to Run
python3 src/run_local_sql.py
