-- CASE 002
-- Philadelphia Crime Data Investigation
-- Initial Data Profile


-- 1. Total number of records

SELECT COUNT(*) AS total_records
FROM crime_incidents;


-- 2. Preview the data

SELECT *
FROM crime_incidents
LIMIT 10;


-- 3. View the database structure

PRAGMA table_info(crime_incidents);


-- 4. Check for duplicate Object IDs

SELECT objectid, COUNT(*) AS duplicate_count
FROM crime_incidents
GROUP BY objectid
HAVING COUNT(*) > 1
ORDER BY duplicate_count DESC;


-- 5. Total unique incidents

SELECT COUNT(DISTINCT objectid) AS unique_incidents
FROM crime_incidents;