import ezdxf

filename = "GRACEONLY WATERS ESTATE_final submission.dxf"
doc = ezdxf.readfile(filename)
ms = doc.modelspace()

hatches = [entity for entity in ms if entity.dxftype() == "HATCH" and entity.dxf.layer == "BRG_DIST"]
print("hatches", len(hatches))

for hatch in hatches[:3]:
    for path in hatch.paths:
        print(type(path))
        try:
            print('vertices', len(path.vertices))
            print(path.vertices[:5])
        except AttributeError:
            edges = getattr(path, 'edges', [])
            print('edges', len(edges))
    print('---')
