-- KPI Report: Average cost and On-time delivery rate
SELECT 
    ROUND(AVG(COALESCE(l.Cost, 0)), 2) AS avg_cost,
    ROUND(AVG(CASE WHEN UPPER(l.OnTime) = 'YES' THEN 1 ELSE 0 END) * 100, 2) AS on_time_rate_percent
FROM logistics l;
