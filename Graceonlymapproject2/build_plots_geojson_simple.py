import csv
import json
import math

PLOT_CSV = "plots.csv"
OUTPUT_GEOJSON = "plots.geojson"

ESTATE_ROTATION_DEG = 11.02
ROT_RAD = math.radians(ESTATE_ROTATION_DEG)
COS_T = math.cos(ROT_RAD)
SIN_T = math.sin(ROT_RAD)

WIDTHS = {
    465: 15.0,
    375: 12.5,
}

features = []

with open(PLOT_CSV) as f:
    reader = csv.DictReader(f)
    for row in reader:
        lat_str = (row.get("Latitude") or "").strip()
        lon_str = (row.get("Longitude") or "").strip()
        size_str = (row.get("Size") or "").strip()
        if not lat_str or not lon_str or not size_str:
            continue
        try:
            plot_id = row.get("PlotID", "").strip()
            lat = float(lat_str)
            lon = float(lon_str)
            size = float(size_str)
        except ValueError:
            continue

        area_key = min(WIDTHS.keys(), key=lambda k: abs(k - size))
        width = WIDTHS[area_key]
        length = size / width if width else math.sqrt(size)
        half_width = width / 2
        half_length = length / 2

        lat_rad = math.radians(lat)
        metres_per_deg_lat = 111320.0
        metres_per_deg_lon = 111320.0 * math.cos(lat_rad)

        footprint = [
            (-half_width, -half_length),
            (half_width, -half_length),
            (half_width, half_length),
            (-half_width, half_length)
        ]

        coords = []
        for x, y in footprint:
            rot_x = x * COS_T - y * SIN_T
            rot_y = x * SIN_T + y * COS_T
            d_lat = rot_y / metres_per_deg_lat
            d_lon = rot_x / metres_per_deg_lon
            coords.append([lon + d_lon, lat + d_lat])
        coords.append(coords[0])

        features.append({
            "type": "Feature",
            "properties": {
                "PlotID": plot_id,
                "Block": row.get("Block"),
                "Size": row.get("Size"),
                "Price": row.get("Price"),
                "Status": row.get("Status")
            },
            "geometry": {"type": "Polygon", "coordinates": [coords]}
        })

geojson = {"type": "FeatureCollection", "features": features}
with open(OUTPUT_GEOJSON, "w") as f:
    json.dump(geojson, f)

print(f"saved {OUTPUT_GEOJSON} with {len(features)} features")
