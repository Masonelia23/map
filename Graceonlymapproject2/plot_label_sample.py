import ezdxf

filename = "GRACEONLY WATERS ESTATE_final submission.dxf"
doc = ezdxf.readfile(filename)
ms = doc.modelspace()
for entity in ms.query('MTEXT[layer=="BRG_DIST"]'):
    text = entity.text
    if 'PLOT' in text.upper():
        loc = entity.dxf.insert
        print(repr(text), (loc.x, loc.y))
        break
