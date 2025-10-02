import ezdxf

filename = "GRACEONLY WATERS ESTATE_final submission.dxf"
doc = ezdxf.readfile(filename)
ms = doc.modelspace()

for i, entity in enumerate(ms.query('MTEXT[layer=="BRG_DIST"]')):
    text = entity.text
    print(i, repr(text[:80]))
    if i >= 20:
        break
