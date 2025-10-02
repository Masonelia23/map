import csv
import json

CENTERS_CSV = "Graceonly waters plot points.csv"
PLOT_CSV = "plots.csv"
OUTPUT_GEOJSON = "plots.geojson"

BOUNDARY_CSV = "GRACEWATERS BOUNDARY.csv"
BOUNDARY_GEOJSON = "boundary.geojson"

WIDTHS = {
    465: 15.0,
    375: 12.5,
}

def normalise_status(value):
    value = (value or "").strip().lower()
    if value in {"available", "sold", "not-for-sale"}:
        return value
    return "not-for-sale"

# Load survey centres (northing stored first in CSV)
centres = {}
with open(CENTERS_CSV) as f:
    reader = csv.reader(f)
    for row in reader:
        if row and row[0].isdigit():
            pid = int(row[0])
            north = float(row[1])
            east = float(row[2])
            centres[pid] = (east, north)

# Load attribute table
plots = []
with open(PLOT_CSV) as f:
    reader = csv.DictReader(f)
    for row in reader:
        pid_str = (row.get("PlotID") or "").strip()
        if not pid_str.isdigit():
            continue
        pid = int(pid_str)
        if pid not in centres:
            continue
        size_str = (row.get("Size") or "").strip()
        if not size_str:
            continue
        try:
            size = float(size_str)
        except ValueError:
            continue
        plots.append((pid, size, row))

def load_boundary_pairs():
    local_points = []
    with open(BOUNDARY_CSV) as f:
        reader = csv.reader(f)
        header = next(reader)
        for row in reader:
            if row and row[0].strip().isdigit():
                north = float(row[1])
                east = float(row[2])
                local_points.append((east, north))

    with open(BOUNDARY_GEOJSON) as f:
        data = json.load(f)
    coords = data["features"][0]["geometry"]["coordinates"][0]
    global_points = [(lon, lat) for lat, lon in coords]
    if len(global_points) > len(local_points):
        global_points = global_points[:-1]

    return local_points, global_points


def fit_affine_transform(local_points, global_points):
    import numpy as np

    A_rows = []
    y_vals = []
    for (east, north), (lon, lat) in zip(local_points, global_points):
        A_rows.append([east, north, 1, 0, 0, 0])
        y_vals.append(lon)
        A_rows.append([0, 0, 0, east, north, 1])
        y_vals.append(lat)

    A = np.array(A_rows)
    y = np.array(y_vals)
    params, *_ = np.linalg.lstsq(A, y, rcond=None)
    return params


local_boundary, global_boundary = load_boundary_pairs()
AFFINE_PARAMS = fit_affine_transform(local_boundary, global_boundary)


def to_lon_lat(east, north):
    a, b, c, d, f, g = AFFINE_PARAMS
    lon = a * east + b * north + c
    lat = d * east + f * north + g
    return lon, lat

features = []
for pid, size, row in plots:
    centre_e, centre_n = centres[pid]
    key = min(WIDTHS, key=lambda v: abs(v - size))
    width = WIDTHS[key]
    length = size / width if width else size ** 0.5
    half_w = width / 2
    half_l = length / 2

    corners = [
        (centre_e - half_w, centre_n - half_l),
        (centre_e + half_w, centre_n - half_l),
        (centre_e + half_w, centre_n + half_l),
        (centre_e - half_w, centre_n + half_l),
    ]

    coords = []
    for east, north in corners:
        lon, lat = to_lon_lat(east, north)
        coords.append([lon, lat])
    coords.append(coords[0])

    features.append({
        "type": "Feature",
        "properties": {
            "PlotID": row.get("PlotID"),
            "Block": row.get("Block"),
            "Size": row.get("Size"),
            "Price": row.get("Price"),
            "Status": normalise_status(row.get("Status"))
        },
        "geometry": {"type": "Polygon", "coordinates": [coords]}
    })

geojson = {"type": "FeatureCollection", "features": features}
with open(OUTPUT_GEOJSON, "w") as f:
    json.dump(geojson, f)

print(f"saved {OUTPUT_GEOJSON} with {len(features)} stylised plots")
