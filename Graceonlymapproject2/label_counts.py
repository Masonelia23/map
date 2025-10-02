import re
import ezdxf
from collections import Counter

doc = ezdxf.readfile("GRACEONLY WATERS ESTATE_final submission.dxf")
ms = doc.modelspace()
pattern = re.compile(r"(\d+)\\~PLOT", re.IGNORECASE)
counts = Counter()
for entity in ms.query('MTEXT[layer=="BRG_DIST"]'):
    match = pattern.search(entity.text)
    if match:
        counts[int(match.group(1))] += 1
print('unique plots', len(counts))
print('total entries', sum(counts.values()))
print('sample', list(counts.items())[:10])
