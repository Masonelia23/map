import csv
import json
import math
import numpy as np
from pyproj import Transformer

# load local boundary pts (E,N)
local = []
with open("GRACEWATERS BOUNDARY.csv") as f:
    reader = csv.reader(f)
    header = next(reader)
    for row in reader:
        if row and row[0].strip().isdigit():
            local.append((float(row[1]), float(row[2])))
local = np.array(local)

# transform target boundary to UTM
transformer = Transformer.from_crs("EPSG:4326", "EPSG:32631", always_xy=True)
with open("boundary.geojson") as f:
    data = json.load(f)
coords = data["features"][0]["geometry"]["coordinates"][0]
coords = [transformer.transform(lon, lat) for lon, lat in coords]
coords = np.array(coords)

n_local = len(local)

best = None

for direction in [1, -1]:
    seq = local if direction == 1 else local[::-1]
    for start in range(len(coords) - n_local + 1):
        subset = coords[start:start+n_local]
        # compute rigid transform using Kabsch
        local_centroid = seq.mean(axis=0)
        target_centroid = subset.mean(axis=0)
        local_centered = seq - local_centroid
        target_centered = subset - target_centroid
        H = local_centered.T @ target_centered
        U, S, Vt = np.linalg.svd(H)
        R = Vt.T @ U.T
        if np.linalg.det(R) < 0:
            Vt[-1, :] *= -1
            R = Vt.T @ U.T
        transformed = local_centered @ R + target_centroid
        errors = np.linalg.norm(transformed - subset, axis=1)
        mean_error = errors.mean()
        if not best or mean_error < best['error']:
            best = {
                'error': mean_error,
                'direction': direction,
                'start': start,
                'rotation_matrix': R,
                'translation': target_centroid - local_centroid @ R,
                'max_error': errors.max()
            }

print(best)
