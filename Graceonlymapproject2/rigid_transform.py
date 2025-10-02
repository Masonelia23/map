import csv
import json
import math
import numpy as np
from pyproj import Transformer

# load local boundary
local = []
with open("GRACEWATERS BOUNDARY.csv") as f:
    reader = csv.reader(f)
    header = next(reader)
    for row in reader:
        if row and row[0].strip().isdigit():
            local.append((float(row[1]), float(row[2])))

# load target boundary
transformer = Transformer.from_crs("EPSG:4326", "EPSG:32631", always_xy=True)
with open("boundary.geojson") as f:
    data = json.load(f)
coords = data["features"][0]["geometry"]["coordinates"][0]
# Use same number of points by selecting evenly
import numpy as np
coords_arr = np.array(coords)
indices = np.linspace(0, len(coords_arr) - 1, len(local), dtype=int)
selected = coords_arr[indices]
target = [transformer.transform(lon, lat) for lon, lat in selected]

# Solve rotation + translation (scale fixed = 1)
# We want to minimize ||R * local + t - target||
local_mat = np.array(local)
target_mat = np.array(target)

local_centroid = local_mat.mean(axis=0)
target_centroid = target_mat.mean(axis=0)
local_centered = local_mat - local_centroid
target_centered = target_mat - target_centroid
H = local_centered.T @ target_centered
U, S, Vt = np.linalg.svd(H)
R = Vt.T @ U.T
if np.linalg.det(R) < 0:
    Vt[-1, :] *= -1
    R = Vt.T @ U.T

angle = math.degrees(math.atan2(R[1, 0], R[0, 0]))
translation = target_centroid - local_centroid @ R.T
print('rotation deg', angle)
print('translation', translation)
# compute errors
transformed = local_mat @ R.T + translation
errors = np.linalg.norm(transformed - target_mat, axis=1)
print('error stats min', errors.min(), 'max', errors.max(), 'mean', errors.mean())
