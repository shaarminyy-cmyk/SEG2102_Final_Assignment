USE sql_injection_experiment;

-- 1. Check total number of records
SELECT COUNT(*) AS total_records
FROM users;

-- 2. Check role distribution
SELECT role, COUNT(*) AS total
FROM users
GROUP BY role;

-- 3. Check status distribution
SELECT status, COUNT(*) AS total
FROM users
GROUP BY status;

-- 4. Check duplicate user IDs
SELECT user_id, COUNT(*) AS duplicate_count
FROM users
GROUP BY user_id
HAVING COUNT(*) > 1;