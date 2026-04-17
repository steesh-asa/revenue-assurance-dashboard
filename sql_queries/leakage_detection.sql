-- =========================================
-- LEAKAGE DETECTION QUERY
-- =========================================

SELECT
    record_id,
    customer_id,
    revenue_type,
    expected_amount,
    billed_amount,
    (expected_amount - billed_amount) AS variance
FROM revenue_records
WHERE (expected_amount - billed_amount) > 10
ORDER BY variance DESC;