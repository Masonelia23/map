import ezdxf

filename = "GRACEONLY WATERS ESTATE_final submission.dxf"
doc = ezdxf.readfile(filename)
ms = doc.modelspace()

entries = []
for entity in ms.query('MTEXT[layer=="BRG_DIST"]'):
    text = entity.text.replace('\\~', ' ')
    if 'Plot ' in text or 'PLOT ' in text:
        loc = entity.dxf.insert
        entries.append((text, (loc.x, loc.y)))

print('entries', len(entries))
for text, loc in entries[:10]:
    print(text.strip(), loc)
