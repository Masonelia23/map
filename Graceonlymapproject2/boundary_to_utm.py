import json
from pyproj import Transformer

transformer = Transformer.from_crs("EPSG:4326", "EPSG:32631", always_xy=True)
with open("boundary.geojson") as f:
    data = json.load(f)
coords = data["features"][0]["geometry"]["coordinates"][0]
utm = [transformer.transform(lon, lat) for lon, lat in coords]
print("range east", min(e for e, _ in utm), max(e for e, _ in utm))
print("range north", min(n for _, n in utm), max(n for _, n in utm))
