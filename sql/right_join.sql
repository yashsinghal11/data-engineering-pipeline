SELECT
    f.date_key,
    f.average_temperature,
    f.max_temperature,
    d.month_name,
    d.year
FROM
    fact_weather_daily AS f
    RIGHT JOIN dim_date AS d ON d.date_key = f.date_key
ORDER BY
    d.date_key ASC
LIMIT
    15;