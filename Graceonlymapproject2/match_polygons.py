import csv
import math
import ezdxf
from pyproj import Transformer


def polygon_area(points):
    area = 0.0
    n = len(points)
    for i in range(n):
        x1, y1 = points[i]
        x2, y2 = points[(i + 1) % n]
        area += x1 * y2 - x2 * y1
    return abs(area) / 2


def dedupe(points):
    if len(points) > 1 and points[0] == points[-1]:
        return points[:-1]
    return points


def centroid(points):
    x_sum = sum(p[0] for p in points)
    y_sum = sum(p[1] for p in points)
    return x_sum / len(points), y_sum / len(points)

# load polygons
polygons = []
doc = ezdxf.readfile("GRACEONLY WATERS ESTATE_final submission.dxf")
ms = doc.modelspace()
for entity in ms.query('LWPOLYLINE'):
    points = [(p[0], p[1]) for p in entity]
    points = dedupe(points)
    if not (3 <= len(points) <= 6):
        continue
    area = polygon_area(points)
    if not (330 <= area <= 500):
        continue
    cx, cy = centroid(points)
    easting = cy
    northing = cx
    polygons.append({'centroid': (easting, northing), 'area': area, 'points': points})

print('polygons', len(polygons))

# load plot centers from plots.csv
transformer = Transformer.from_crs("EPSG:4326", "EPSG:32631", always_xy=True)
plots = []
with open("plots.csv") as f:
    reader = csv.DictReader(f)
    for row in reader:
        lon = float(row['Longitude'])
        lat = float(row['Latitude'])
        e, n = transformer.transform(lon, lat)
        plots.append({'id': row['PlotID'], 'centroid': (e, n)})

print('plots', len(plots))

# match by nearest centroid
used = set()
match_distances = []
for plot in plots:
    e_plot, n_plot = plot['centroid']
    best = None
    best_idx = None
    for idx, poly in enumerate(polygons):
        if idx in used:
            continue
        e_poly, n_poly = poly['centroid']
        dist = math.hypot(e_plot - e_poly, n_plot - n_poly)
        if best is None or dist < best:
            best = dist
            best_idx = idx
    if best is None:
        continue
    used.add(best_idx)
    match_distances.append(best)

print('matched', len(match_distances))
if match_distances:
    print('dist stats min', min(match_distances), 'max', max(match_distances))
    match_distances.sort()
    print('median', match_distances[len(match_distances)//2])
