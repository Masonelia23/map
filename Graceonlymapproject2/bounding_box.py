import ezdxf

filename = "GRACEONLY WATERS ESTATE_final submission.dxf"
doc = ezdxf.readfile(filename)
ms = doc.modelspace()

xs, ys = [], []
for entity in ms.query('LWPOLYLINE'):
    for x, y, *_ in entity.get_points():
        xs.append(x)
        ys.append(y)

print('x range', min(xs), max(xs))
print('y range', min(ys), max(ys))
