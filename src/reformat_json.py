import os
import json

folder_path = "./data/archive"
output_json_path = "./data/flattened_categories.json"

flattened = []

for filename in os.listdir(folder_path):
    if filename.endswith(".json") and "_category_id" in filename:
        region = filename.split("_")[0]
        filepath = os.path.join(folder_path, filename)
        
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
            for item in data.get("items", []):
                cat_id = item.get("id")
                title = item.get("snippet", {}).get("title")
                if cat_id and title:
                    flattened.append({
                        "id": cat_id,
                        "region": region,
                        "title": title
                    })

with open(output_json_path, "w", encoding="utf-8") as f_out:
    for entry in flattened:
        f_out.write(json.dumps(entry) + "\n")

print(f"Flattened JSON written to: {output_json_path}")
