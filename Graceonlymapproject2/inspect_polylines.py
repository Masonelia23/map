from extract_polylines import extract

geoms = extract('GRACEONLY WATERS ESTATE_final submission.dxf')
print('total', len(geoms))
for g in geoms[:5]:
    print(g['type'], g['layer'], len(g['points']))
    print(g['points'][:5])
