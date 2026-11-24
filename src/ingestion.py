import json
import os
import requests
url="https://archive-api.open-meteo.com/v1/archive"
params={"latitude":"29.8543","longitude":"77.8880","start_date":"2024-01-01","end_date":"2024-12-31","models":"era5","timezone":"Asia/Kolkata","hourly": (
        "temperature_2m,dew_point_2m,precipitation,snowfall,"
        "shortwave_radiation,direct_radiation,pressure_msl,"
        "cloud_cover_low,cloud_cover_mid,cloud_cover_high,"
        "wind_speed_10m,wind_speed_100m,"
        "wind_direction_10m,wind_direction_100m,wind_gusts_10m,"
        "soil_temperature_0_to_7cm,soil_temperature_7_to_28cm,"
        "soil_temperature_28_to_100cm,soil_temperature_100_to_255cm,"
        "soil_moisture_0_to_7cm,soil_moisture_7_to_28cm,"
        "soil_moisture_28_to_100cm,soil_moisture_100_to_255cm"
    )}
response=requests.get(url,params=params,timeout=60)
response.raise_for_status()
data=response.json()
os.makedirs("data",exist_ok=True)

with open("data/ingestion_data.json","w",encoding="utf-8") as file:
     json.dump(data,file,indent=4)
     
print("data Fetched successfully!")

print("status code is ",response.status_code)
print("location",data.get("timezone"))
print("hourly variables :", list(data.get("hourly",{}).keys()))

print("total timestamps :",len(data.get("hourly",{}).get("time",[])))

