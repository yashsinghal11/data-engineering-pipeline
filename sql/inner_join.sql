SELECT
     f.date_key,
     f.average_temperature,
     f.max_temperature,
     d.month_name,
     d.year,
     d.day_of_week
FROM
     fact_weather_daily as f
     INNER JOIN dim_date AS d ON f.date_key = d.date_key
ORDER bY
     f.date_key ASC
LIMIT
     10 ;