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

areas = []
for entity in ms.query('LWPOLYLINE'):
    points = [(p[0], p[1]) for p in entity]
    if len(points) < 3:
        continue
    points = dedupe(points)
    if len(points) < 3:
        continue
    area = polygon_area(points)
    areas.append(area)

bins = Counter(int(area // 50) * 50 for area in areas if area < 1000)
for bin_start, count in sorted(bins.items()):
    print(f"{bin_start}-{bin_start+50}: {count}")
print('total areas', len(areas))
