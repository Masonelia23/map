import csv
import math
import numpy as np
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

pairs = []
for pid, (lon, lat) in latlon.items():
    if pid in local:
        e, n = transformer.transform(lon, lat)
        pairs.append((local[pid][0], local[pid][1], e, n))

print('pairs', len(pairs))
A = []
B = []
for x, y, X, Y in pairs:
    A.append([x, -y, 1, 0])
    B.append(X)
    A.append([y, x, 0, 1])
    B.append(Y)
A = np.array(A)
B = np.array(B)
params, residuals, rank, s = np.linalg.lstsq(A, B, rcond=None)
a, b, tx, ty = params
scale = math.sqrt(a*a + b*b)
rotation = math.degrees(math.atan2(b, a))
print('a', a, 'b', b, 'tx', tx, 'ty', ty)
print('scale', scale, 'rotation deg', rotation)
print('residual', residuals)
