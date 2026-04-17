-- =========================================
-- REVENUE RECONCILIATION (MONTH-END CHECK)
-- =========================================

SELECT
    revenue_type,
    SUM(expected_amount) AS total_expected,
    SUM(billed_amount) AS total_billed,
    SUM(expected_amount - billed_amount) AS variance,
    CASE 
        WHEN SUM(expected_amount) = 0 THEN 0
        ELSE (SUM(billed_amount) / SUM(expected_amount)) * 100
    END AS billing_accuracy
FROM revenue_records
GROUP BY revenue_type
ORDER BY variance DESC;