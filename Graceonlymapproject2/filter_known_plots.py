import json

with open("plots.geojson") as f:
    data = json.load(f)

filtered = [feature for feature in data["features"] if (feature.get("properties", {}).get("Status", "")) != "unknown"]
print("filtered features", len(filtered))
data["features"] = filtered

with open("plots.geojson", "w") as f:
    json.dump(data, f)
