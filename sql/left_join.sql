SELECT
     d.date_key,
     d.year,
     d.month_name,
     f.average_temperature,
     f.total_precipitation
FROM
     dim_date AS d
     LEFT JOIN fact_weather_daily AS f ON d.date_key = f.date_key
ORDER BY
     d.date_key DESC
LIMIT
     15;