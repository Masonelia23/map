from pathlib import Path


def read_pairs(path):
    lines = Path(path).read_text().splitlines()
    it = iter(lines)
    for code_line in it:
        value_line = next(it)
        yield int(code_line.strip()), value_line.rstrip()


def parse_lwpolyline(pairs, start_index):
    layer = None
    points = []
    x_tmp = None
    i = start_index + 1
    while i < len(pairs):
        code, value = pairs[i]
        if code == 0:
            break
        if code == 8:
            layer = value.strip()
        elif code == 10:
            x_tmp = float(value)
        elif code == 20:
            if x_tmp is None:
                raise ValueError("Encountered Y without X in LWPOLYLINE")
            points.append((x_tmp, float(value)))
            x_tmp = None
        i += 1
    return i, {"type": "LWPOLYLINE", "layer": layer, "points": points}


def parse_polyline(pairs, start_index):
    layer = None
    points = []
    i = start_index + 1
    while i < len(pairs):
        code, value = pairs[i]
        if code == 0 and value == "SEQEND":
            break
        if code == 8:
            layer = value.strip()
        elif code == 0 and value == "VERTEX":
            i, vertex = parse_vertex(pairs, i)
            points.append(vertex)
            continue
        i += 1
    return i + 1, {"type": "POLYLINE", "layer": layer, "points": points}


def parse_vertex(pairs, start_index):
    x = y = None
    i = start_index + 1
    while i < len(pairs):
        code, value = pairs[i]
        if code == 0:
            break
        if code == 10:
            x = float(value)
        elif code == 20:
            y = float(value)
        i += 1
    if x is None or y is None:
        raise ValueError("Incomplete vertex definition")
    return i, (x, y)


def extract(path):
    pairs = list(read_pairs(path))
    in_entities = False
    geometries = []
    i = 0
    while i < len(pairs):
        code, value = pairs[i]
        if code == 0 and value == "SECTION":
            next_code, next_value = pairs[i + 1]
            if next_code == 2 and next_value == "ENTITIES":
                in_entities = True
                i += 2
                continue
        if code == 0 and value == "ENDSEC" and in_entities:
            in_entities = False
            i += 1
            continue
        if in_entities and code == 0:
            if value == "LWPOLYLINE":
                i, geom = parse_lwpolyline(pairs, i)
                geometries.append(geom)
                continue
            if value == "POLYLINE":
                i, geom = parse_polyline(pairs, i)
                geometries.append(geom)
                continue
        i += 1
    return geometries


if __name__ == "__main__":
    import sys
    path = sys.argv[1]
    geoms = extract(path)
    layers = {}
    for g in geoms:
        layers.setdefault(g["layer"], 0)
        layers[g["layer"]] += 1
    for layer, count in sorted(layers.items(), key=lambda x: (-x[1], x[0]))[:20]:
        print(layer, count)
    print("total", len(geoms))
