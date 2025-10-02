import ezdxf
from collections import Counter

doc = ezdxf.readfile("GRACEONLY WATERS ESTATE_final submission.dxf")
ms = doc.modelspace()

sizes = []
for entity in ms.query('LWPOLYLINE'):
    if not entity.closed:
        continue
    points = [(p[0], p[1]) for p in entity]
    if len(points) < 3:
        continue
    area = abs(entity.area())
    sizes.append((len(points), area, entity.dxf.layer))

print('closed polylines', len(sizes))
print('sample', sizes[:5])

count_by_layer = Counter(layer for _, _, layer in sizes)
print('layer counts', count_by_layer.most_common(10))

areas = sorted(area for _, area, _ in sizes)
print('min area', areas[0], 'median', areas[len(areas)//2], 'max', areas[-1])
