import json
from statistics import mean

with open("plots.geojson") as f:
    data = json.load(f)

lons, lats = [], []
for feature in data["features"]:
    for lon, lat in feature["geometry"]["coordinates"][0][:-1]:
        lons.append(lon)
        lats.append(lat)

print("mean lat", mean(lats))
print("mean lon", mean(lons))
