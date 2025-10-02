import csv
import statistics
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
            local[pid] = (float(row[1]), float(row[2]))

off_e = []
off_n = []
for pid, (lon, lat) in latlon.items():
    if pid in local:
        e, n = transformer.transform(lon, lat)
        e_loc, n_loc = local[pid]
        off_e.append(e - e_loc)
        off_n.append(n - n_loc)

print('count', len(off_e))
print('median', statistics.median(off_e), statistics.median(off_n))
print('mean', sum(off_e)/len(off_e), sum(off_n)/len(off_n))
print('stdev', statistics.pstdev(off_e), statistics.pstdev(off_n))
