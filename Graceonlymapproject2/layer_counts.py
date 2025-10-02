from collections import Counter
from extract_polylines import extract

geoms = extract('GRACEONLY WATERS ESTATE_final submission.dxf')
counts = Counter(g['layer'] for g in geoms)
for layer, count in counts.most_common():
    if layer and 'PLOT' in layer.upper():
        print(layer, count)
print('done')
