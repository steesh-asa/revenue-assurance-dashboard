-- =========================================
-- REGIONAL REVENUE RISK ANALYSIS
-- =========================================

SELECT
    region,
    COUNT(*) AS total_records,
    SUM(CASE WHEN (expected_amount - billed_amount) > 10 THEN 1 ELSE 0 END) AS leakage_cases,
    AVG(expected_amount - billed_amount) AS avg_variance,
    (SUM(CASE WHEN (expected_amount - billed_amount) > 10 THEN 1 ELSE 0 END) * 100.0 / COUNT(*)) AS leakage_rate_percent
FROM revenue_records
GROUP BY region
ORDER BY leakage_rate_percent DESC;