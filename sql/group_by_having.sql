SELECT
    d.year,
    d.month,
    d.month_name,
    AVG(f.average_temperature) AS avg_temperature,
    COUNT(*) AS total_records
FROM
   fact_weather_daily f
JOIN dim_date d
    ON f.date_key = d.date_key
GROUP BY d.year, d.month, d.month_name
ORDER BY d.year ASC, d.month ASC;