import json

DELTA_LAT = -7.013289907309428e-05
DELTA_LON = -0.0006297005446755932

with open("plots.geojson") as f:
    data = json.load(f)

for feature in data["features"]:
    coords = feature["geometry"]["coordinates"][0]
    shifted = []
    for lon, lat in coords:
        shifted.append([lon + DELTA_LON, lat + DELTA_LAT])
    feature["geometry"]["coordinates"][0] = shifted

with open("plots.geojson", "w") as f:
    json.dump(data, f)

print("shifted", len(data["features"]))
