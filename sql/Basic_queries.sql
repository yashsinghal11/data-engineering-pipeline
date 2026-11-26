SELECT
     date_key,
     average_temperature,
     min_temperature,
     max_temperature
FROM
     fact_weather_daily
WHERE
     average_temperature > 15
ORDER bY
     average_temperature DESC
LIMIT
     10;