import pandas as pd
df=pd.read_json("data/ingestion_Data.json")

hourly_data=df["hourly"]

new_df=pd.DataFrame(hourly_data.to_dict())

clean_df = new_df.copy()

clean_df["time"] = pd.to_datetime(clean_df["time"])

print(clean_df["time"].dtype)
print(clean_df["time"].head())

print("Missing values:")
print(clean_df.isnull().sum())

print(clean_df.duplicated().sum())
print(clean_df["time"].duplicated().sum())


cloud_cols=["cloud_cover_low","cloud_cover_mid","cloud_cover_high"]

print(((clean_df[cloud_cols]<0)|(clean_df[cloud_cols]>100)).sum())

wind_cols=["wind_direction_10m","wind_direction_100m"]
print(((clean_df[wind_cols]<0) | (clean_df[wind_cols]>360)).sum())


check_cols=["precipitation","snowfall","shortwave_radiation","direct_radiation","wind_speed_10m","wind_speed_100m","wind_gusts_10m"]

print((clean_df[check_cols]<0).sum())


print(clean_df["time"].is_monotonic_increasing)

print
print(clean_df["time"].head(5))
print(clean_df["time"].tail(5))