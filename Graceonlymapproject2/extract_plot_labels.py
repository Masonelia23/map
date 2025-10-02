import re
import ezdxf

doc = ezdxf.readfile('GRACEONLY WATERS ESTATE_final submission.dxf')
ms = doc.modelspace()
labels = []
pattern = re.compile(r'(\d+)\\~PLOT', re.IGNORECASE)
for entity in ms.query('MTEXT[layer=="BRG_DIST"]'):
    text = entity.text
    match = pattern.search(text)
    if match:
        plot_id = int(match.group(1))
        insert = entity.dxf.insert
        labels.append((plot_id, insert.x, insert.y))
print('labels', len(labels))
print(labels[:10])
