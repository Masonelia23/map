import csv
import json
import math

import ezdxf
from pyproj import Transformer

DXF_PATH = "GRACEONLY WATERS ESTATE_final submission.dxf"
CENTERS_CSV = "Graceonly waters plot points.csv"
ATTR_CSV = "plots.csv"
OUTPUT_GEOJSON = "plots.geojson"

# Load plot centres (Graceonly CSV stores northing then easting)
centres = {}
with open(CENTERS_CSV) as f:
    reader = csv.reader(f)
    for row in reader:
        if row and row[0].isdigit():
            pid = int(row[0])
            north = float(row[1])
            east = float(row[2])
            centres[pid] = (east, north)

# Load metadata
metadata = {}
with open(ATTR_CSV) as f:
    reader = csv.DictReader(f)
    for row in reader:
        pid_str = row.get("PlotID", "").strip()
        if not pid_str.isdigit():
            continue
        metadata[int(pid_str)] = row

# Helpers

def dedupe(points):
    if len(points) > 1 and points[0] == points[-1]:
        return points[:-1]
    return points


def polygon_area(points):
    area = 0.0
    n = len(points)
    for i in range(n):
        x1, y1 = points[i]
        x2, y2 = points[(i + 1) % n]
        area += x1 * y2 - x2 * y1
    return abs(area) / 2


def centroid(points):
    x = sum(p[0] for p in points) / len(points)
    y = sum(p[1] for p in points) / len(points)
    return x, y

# Extract all candidate polygons and keep only the largest per centroid

doc = ezdxf.readfile(DXF_PATH)
ms = doc.modelspace()

candidates = []
for entity in ms.query('LWPOLYLINE'):
    raw_points = [(p[0], p[1]) for p in entity]
    raw_points = dedupe(raw_points)
    if len(raw_points) < 3 or len(raw_points) > 12:
        continue
    area = polygon_area(raw_points)
    if area < 100:
        continue
    candidates.append({
        "points": raw_points,
        "centroid": centroid(raw_points),
        "area": area
    })

# For each centre, choose the largest polygon whose centroid is closest to it
assigned = {}
for pid, centre in centres.items():
    best_poly = None
    best_dist = None
    for poly in candidates:
        cx, cy = poly["centroid"]
        dist = math.hypot(cx - centre[0], cy - centre[1])
        if best_poly is None or dist < best_dist or (abs(dist - best_dist) < 1e-6 and poly["area"] > best_poly["area"]):
            best_poly = poly
            best_dist = dist
    if best_poly:
        assigned[pid] = best_poly

print(f"assigned plots: {len(assigned)}")

utm32_to_wgs84 = Transformer.from_crs("EPSG:32632", "EPSG:4326", always_xy=True)

features = []
missing_meta = 0
for pid, poly in assigned.items():
    centre_e, centre_n = centres[pid]
    centroid_e, centroid_n = poly["centroid"]
    dx = centre_e - centroid_e
    dy = centre_n - centroid_n
    adjusted = [(x + dx, y + dy) for x, y in poly["points"]]

    coords = []
    for east, north in adjusted:
        lon, lat = utm32_to_wgs84.transform(east, north)
        coords.append([lon, lat])
    if coords[0] != coords[-1]:
        coords.append(coords[0])

    props = metadata.get(pid)
    if props is None:
        missing_meta += 1
        props_dict = {
            "PlotID": str(pid),
            "Block": None,
            "Size": None,
            "Price": None,
            "Status": "unknown"
        }
    else:
        props_dict = {
            "PlotID": props.get("PlotID"),
            "Block": props.get("Block"),
            "Size": props.get("Size"),
            "Price": props.get("Price"),
            "Status": props.get("Status") or "unknown"
        }

    features.append({
        "type": "Feature",
        "properties": props_dict,
        "geometry": {"type": "Polygon", "coordinates": [coords]}
    })

print(f"total features {len(features)} missing_meta {missing_meta}")

geojson = {"type": "FeatureCollection", "features": features}
with open(OUTPUT_GEOJSON, "w") as f:
    json.dump(geojson, f)
print(f"saved {OUTPUT_GEOJSON}")
