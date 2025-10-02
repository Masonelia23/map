import ezdxf

filename = "GRACEONLY WATERS ESTATE_final submission.dxf"
doc = ezdxf.readfile(filename)
ms = doc.modelspace()
count = 0
for entity in ms.query('TEXT'):
    text = entity.dxf.text
    if text.strip():
        loc = entity.dxf.insert
        print(text.strip(), (loc.x, loc.y), entity.dxf.layer)
        count += 1
    if count >= 20:
        break
print('total TEXT', len(ms.query('TEXT')))
