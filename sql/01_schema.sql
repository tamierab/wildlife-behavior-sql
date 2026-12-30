CREATE TABLE IF NOT EXISTS wildlife_observations (
    observation_id INTEGER PRIMARY KEY,
    species TEXT NOT NULL,
    observed_at TEXT NOT NULL,
    latitude REAL,
    longitude REAL,
    habitat TEXT,
    behavior TEXT,
    temp_c REAL
);
