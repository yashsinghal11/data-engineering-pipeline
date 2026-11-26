SELECT
     date_key,
     average_temperature,
     RANK() OVER(
          ORDER BY
               average_temperature DESC
     ) as rank_no,
     DENSE_RANK() OVER(
          ORDER BY
               average_temperature DESC
     ) As dense_rank_no
FROM
     fact_weather_daily
ORDER BY
     average_temperature DESC
LIMIT
     5;