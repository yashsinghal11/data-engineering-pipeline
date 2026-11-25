
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = (
    SparkSession.builder
    .appName("WeatherDataPipeline")
    .getOrCreate()
)



path = "data/silver/weather/weather_cleaned.parquet"

spark_df = spark.read.parquet(path)

daily_weather_df = spark_df.withColumn(
    "date",
    F.to_date(F.col("time"))
)



daily_summary_df = daily_weather_df.groupBy("date").agg(

    F.round(
        F.avg("temperature_2m"), 2
    ).alias("average_temperature"),

    F.round(
        F.min("temperature_2m"), 2
    ).alias("min_temperature"),

    F.round(
        F.max("temperature_2m"), 2
    ).alias("max_temperature"),

    F.round(
        F.sum("precipitation"), 2
    ).alias("total_precipitation")
)

daily_summary_df = daily_summary_df.orderBy("date")

daily_summary_df.show(10, truncate=False)

print("Total records:", daily_summary_df.count())


