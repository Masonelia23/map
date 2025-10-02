import ezdxf
from collections import Counter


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

sizes = []
for entity in ms.query('LWPOLYLINE'):
    points = [(p[0], p[1]) for p in entity]
    if len(points) < 3:
        continue
    points = dedupe(points)
    if len(points) < 3:
        continue
    area = polygon_area(points)
    if area < 1e-2:
        continue
    sizes.append((len(points), area, entity.dxf.layer, points))

print('polylines', len(sizes))

count_by_layer = Counter(layer for _, _, layer, _ in sizes)
print('layer counts', count_by_layer.most_common(10))

areas = sorted(area for _, area, _, _ in sizes)
print('min area', areas[0], 'median', areas[len(areas)//2], 'max', areas[-1])

# find ones around typical plot areas
selected = [(len_pts, area, layer) for len_pts, area, layer, _ in sizes if 350 <= area <= 600]
print('potential plots', len(selected))
print(selected[:10])
