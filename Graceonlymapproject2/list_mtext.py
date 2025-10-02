import ezdxf

filename = "GRACEONLY WATERS ESTATE_final submission.dxf"
doc = ezdxf.readfile(filename)
ms = doc.modelspace()

count = 0
for entity in ms.query('MTEXT[layer=="BRG_DIST"]'):
    text = entity.text.strip()
    if text:
        loc = entity.dxf.insert
        print(text[:60], (loc.x, loc.y))
        count += 1
    if count >= 20:
        break
print('total', len(ms.query('MTEXT[layer=="BRG_DIST"]')))
