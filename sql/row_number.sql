SELECT
     date_key,
     average_temperature,
     row_number() OVER(
          ORDER BY
               average_temperature DESC
     ) as rn
from
     fact_weather_daily
ORDER BY
     average_temperature DESC
LIMIT
     10;