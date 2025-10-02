import ezdxf

doc = ezdxf.readfile('GRACEONLY WATERS ESTATE_final submission.dxf')
ms = doc.modelspace()
labels = []
for entity in ms.query('MTEXT[layer=="BRG_DIST"]'):
    text = entity.text
    if 'PLOT' in text.upper():
        labels.append(text)
print(len(labels))
