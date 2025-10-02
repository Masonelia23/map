import csv
import json
import math
from pyproj import Transformer

# Load local boundary points
local = []
with open("GRACEWATERS BOUNDARY.csv") as f:
    reader = csv.reader(f)
    next(reader)  # header
    for row in reader:
        if row and row[0].strip().isdigit():
            local.append((float(row[1]), float(row[2])))

# Load target boundary (lat/lon -> UTM)
transformer = Transformer.from_crs("EPSG:4326", "EPSG:32631", always_xy=True)
with open("boundary.geojson") as f:
    data = json.load(f)
coords = data["features"][0]["geometry"]["coordinates"][0]
utm = [transformer.transform(lon, lat) for lon, lat in coords[:len(local)]]

if len(local) != len(utm):
    raise SystemExit("Point count mismatch: local {} target {}".format(len(local), len(utm)))

# Solve similarity transform using least squares: x' = a*x - b*y + tx, y' = b*x + a*y + ty
import numpy as np
A = []
Bx = []
By = []
for (x, y), (X, Y) in zip(local, utm):
    A.append([x, -y, 1, 0])
    A.append([y, x, 0, 1])
    Bx.append(X)
    By.append(Y)
A = np.array(A)
B = np.array(Bx + By)
# Actually restructure to stack: [X1, Y1, X2, Y2, ...]. We'll adjust
A = []
B = []
for (x, y), (X, Y) in zip(local, utm):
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
print('residuals', residuals)
