import csv
from pyproj import Transformer

transformer = Transformer.from_crs("EPSG:4326", "EPSG:32631", always_xy=True)

latlon = {}
with open("plots.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        pid = int(row["PlotID"])
        lon = float(row["Longitude"])
        lat = float(row["Latitude"])
        latlon[pid] = (lon, lat)

local = {}
with open("Graceonly waters plot points.csv") as f:
    for row in csv.reader(f):
        if row and row[0].isdigit():
            pid = int(row[0])
            east = float(row[1])
            north = float(row[2])
            local[pid] = (east, north)

pairs = []
for pid, (lon, lat) in latlon.items():
    if pid in local:
        e_utm, n_utm = transformer.transform(lon, lat)
        e_loc, n_loc = local[pid]
        pairs.append((e_utm - e_loc, n_utm - n_loc))

print("matches", len(pairs))
if pairs:
    avg_e = sum(p[0] for p in pairs) / len(pairs)
    avg_n = sum(p[1] for p in pairs) / len(pairs)
    print("avg offset", avg_e, avg_n)
    print("first few", pairs[:5])
