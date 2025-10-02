import json

MAX_FEATURES = 300

with open("plots.geojson") as f:
    data = json.load(f)

def plot_id(feature):
    pid = feature.get("properties", {}).get("PlotID", "")
    try:
        return int(pid)
    except (ValueError, TypeError):
        return 10**9

data["features"].sort(key=plot_id)
limited = data["features"][:MAX_FEATURES]

print(f"original features {len(data['features'])}")
print(f"writing {len(limited)} features")

data["features"] = limited

with open("plots.geojson", "w") as f:
    json.dump(data, f)
