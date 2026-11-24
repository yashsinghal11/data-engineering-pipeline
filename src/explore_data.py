import pandas as pd
df=pd.read_json("data/ingestion_data.json")
'''
df.info()
df.columns
df.isnull().sum()
df.head()
print(type(df.loc["time", "hourly"]))
print(df.loc["time", "hourly"][:5])
print(df.index.tolist())
'''
hourly_data=print(df["hourly"]["time"])

# converted hourly data of list to dictionary to get confirm how many keys hourly has

hourly_data=df["hourly"]
print(hourly_data)

hourly_dict=hourly_data.to_dict()
print(hourly_dict.keys())


new_df=pd.DataFrame(hourly_dict)

print(new_df.head())

print(new_df.info())
print(new_df.shape)

print(new_df["time"].dtype)
new_df["time"]=pd.to_datetime(new_df["time"])
print(new_df["time"].dtype)
# checked null values count in each
print(new_df.isnull().sum())
# checked du-licate exist or not
print(new_df.duplicated().sum())
# checked description like mean,min,max of each
print(new_df.describe())


print(new_df.min(numeric_only=True))
print(new_df.max(numeric_only=True))


print((new_df["dew_point_2m"]>new_df["temperature_2m"]).sum())

cols=["precipitation","snowfall","shortwave_radiation","direct_radiation","wind_speed_10m","wind_gusts_10m"]
print((new_df[cols]<0).sum())
cloud_cols=["cloud_cover_low","cloud_cover_mid","cloud_cover_high"]
print(((new_df[cloud_cols]>0) | (new_df[cloud_cols]<100)).sum())


print(new_df[cloud_cols].min())
print(new_df[cloud_cols].max())

#checked when my wind feilds are in between 0 and 360degree
#its to heck if more than 360 and <0 are exist or not .
wind_cols=["wind_direction_10m","wind_direction_100m"]

print(((new_df[wind_cols]>0) | (new_df[wind_cols]<360)).sum())

# checked precipitation in out of 8784 at what time it is 0 and greater than 0
print((new_df["precipitation"] == 0).sum())
print((new_df["precipitation"] > 0).sum())