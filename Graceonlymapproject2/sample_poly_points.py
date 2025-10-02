import ezdxf

doc = ezdxf.readfile("GRACEONLY WATERS ESTATE_final submission.dxf")
ms = doc.modelspace()
for entity in ms.query('LWPOLYLINE'):
    pts = [(p[0], p[1]) for p in entity]
    if len(pts) >= 4:
        print(pts[:4])
        break
