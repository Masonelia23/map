import csv
import json

OFFSET_E = 167863.27832504277
OFFSET_N = 495763.9500706015

local = []
with open("GRACEWATERS BOUNDARY.csv") as f:
    reader = csv.reader(f)
    next(reader)
    for row in reader:
        if row and row[0].strip().isdigit():
            local.append((float(row[1]), float(row[2])))

with open("boundary.geojson") as f:
    target = json.load(f)
coords = target["features"][0]["geometry"]["coordinates"][0]

print('local points', len(local))
print('target points', len(coords))

# convert target lat/lon to UTM using same offset as simple translation
from pyproj import Transformer
transformer = Transformer.from_crs("EPSG:4326", "EPSG:32631", always_xy=True)
target_utm = [transformer.transform(lon, lat) for lon, lat in coords]

# compare shifted locals to target
shifted = [(x + OFFSET_E, y + OFFSET_N) for x, y in local]

for (sx, sy), (tx, ty) in zip(shifted, target_utm):
    diff = (tx - sx, ty - sy)
    print('diff', diff)
