import ezdxf
import math

TARGET_E = 531570.033
TARGET_N = 287337.487

# assume DXF coordinates may be swapped: x ~ northing, y ~ easting

doc = ezdxf.readfile("GRACEONLY WATERS ESTATE_final submission.dxf")
ms = doc.modelspace()

best = None
for entity in ms.query('LWPOLYLINE'):
    for x, y, *_ in entity.get_points():
        # treat x as northing, y as easting
        en = (y, x)
        dist = math.hypot(en[0] - TARGET_E, en[1] - TARGET_N)
        if best is None or dist < best[0]:
            best = (dist, en, (x, y))

print('best distance', best[0])
print('converted (E,N)', best[1])
print('raw (x,y)', best[2])
