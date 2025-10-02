import ezdxf


def polygon_area(points):
    area = 0.0
    n = len(points)
    for i in range(n):
        x1, y1 = points[i]
        x2, y2 = points[(i + 1) % n]
        area += x1 * y2 - x2 * y1
    return area / 2


def polygon_centroid(points):
    area_2 = polygon_area(points)
    if area_2 == 0:
        xs = [p[0] for p in points]
        ys = [p[1] for p in points]
        return sum(xs)/len(xs), sum(ys)/len(ys)
    cx = cy = 0.0
    n = len(points)
    for i in range(n):
        x1, y1 = points[i]
        x2, y2 = points[(i + 1) % n]
        cross = x1 * y2 - x2 * y1
        cx += (x1 + x2) * cross
        cy += (y1 + y2) * cross
    area = area_2 * 3
    return cx / (6 * area_2), cy / (6 * area_2)


def dedupe(points):
    if len(points) > 1 and points[0] == points[-1]:
        return points[:-1]
    return points


doc = ezdxf.readfile("GRACEONLY WATERS ESTATE_final submission.dxf")
ms = doc.modelspace()

centroids = []
for entity in ms.query('LWPOLYLINE'):
    points = [(p[0], p[1]) for p in entity]
    points = dedupe(points)
    if len(points) < 3 or len(points) > 6:
        continue
    area = abs(polygon_area(points))
    if 330 <= area <= 500:
        centroids.append(polygon_centroid(points))

print('centroid count', len(centroids))
unique = {}
for cx, cy in centroids:
    key = (round(cx, 3), round(cy, 3))
    unique[key] = (cx, cy)
print('unique approx', len(unique))
