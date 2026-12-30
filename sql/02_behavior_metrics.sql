-- 1. Behavior breakdown per species
SELECT
	species,
	behavior,
	COUNT(*) AS sighting_count,
	ROUND(AVG(temp_c),1) AS avg_temp_c
FROM wildlife_observations
GROUP BY species, behavior
ORDER BY sighting_count DESC, species ASC;
-- 2. Hour-of-day activity (diel pattern)
SELECT
	species,
	CAST(strftime('%H', observed_at) AS INTEGER) AS hour_of_day, 
	COUNT(*) AS sightings
FROM wildlife_observations
GROUP BY species, hour_of_day
ORDER BY species, hour_of_day;
