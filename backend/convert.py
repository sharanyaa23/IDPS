import json

# Load the JSON array
with open("eve_array.json") as f:
    data = json.load(f)

# Write as LDJSON
with open("eve.json", "w") as f:
    for entry in data:
        f.write(json.dumps(entry) + "\n")
