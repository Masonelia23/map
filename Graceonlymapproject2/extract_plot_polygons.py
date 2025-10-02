import ezdxf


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


doc = ezdxf.readfile("GRACEONLY WATERS ESTATE_final submission.dxf")
ms = doc.modelspace()
polygons = []
for entity in ms.query('LWPOLYLINE'):
    points = [(p[0], p[1]) for p in entity]
    points = dedupe(points)
    if len(points) < 3:
        continue
    area = polygon_area(points)
    layer = entity.dxf.layer
    polygons.append((layer, area, points))

polygons.sort(key=lambda tup: tup[1])
print('total polys', len(polygons))
print('smallest 5')
for layer, area, pts in polygons[:5]:
    print(layer, area, len(pts))
print('largest 5')
for layer, area, pts in polygons[-5:]:
    print(layer, area, len(pts))

# bucket by layer
from collections import Counter
layer_counts = Counter(layer for layer, _, _ in polygons)
print(layer_counts.most_common(10))
