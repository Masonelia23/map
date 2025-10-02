import ezdxf

filename = "GRACEONLY WATERS ESTATE_final submission.dxf"
doc = ezdxf.readfile(filename)
ms = doc.modelspace()
counts = {}
for entity in ms:
    key = (entity.dxftype(), entity.dxf.layer)
    counts[key] = counts.get(key, 0) + 1

for (etype, layer), count in sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:20]:
    print(f"{etype:15} {layer:25} {count}")
