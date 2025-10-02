import csv
import json

local = []
with open("GRACEWATERS BOUNDARY.csv") as f:
    reader = csv.reader(f)
    header = next(reader)
    for row in reader:
        if row and row[0].strip().isdigit():
            local.append((float(row[1]), float(row[2])))
print('local points', len(local))
print(local)

with open("boundary.geojson") as f:
    data = json.load(f)
coords = data["features"][0]["geometry"]["coordinates"][0]
print('geojson points', len(coords))
print(coords)
