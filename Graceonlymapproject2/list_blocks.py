import ezdxf

filename = "GRACEONLY WATERS ESTATE_final submission.dxf"
doc = ezdxf.readfile(filename)
ms = doc.modelspace()

counts = {}
for entity in ms.query('INSERT'):
    name = entity.dxf.name
    counts[name] = counts.get(name, 0) + 1

for name, count in sorted(counts.items(), key=lambda item: -item[1])[:20]:
    print(name, count)
