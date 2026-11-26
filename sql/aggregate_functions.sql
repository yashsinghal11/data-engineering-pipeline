SELECT
     COUNT(*) as total_weather_records,
     AVG(average_temperature) as overall_average_temperature,
     MIN(min_temperature) as min_temperature,
     MAX(max_temperature) as max_tempreature,
     SUM(total_precipitation) as total_precipitation
FROM
     fact_weather_daily;