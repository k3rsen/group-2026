import csv
import json
def csv_to_json(csv_path, json_path):
    with open(csv_path, encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        result = []
        for row in reader:
            row["age"] = int(row["age"])
            row["grade"] = int(row["grade"])
            result.append(row)
    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(result, file, ensure_ascii=False, indent=2)
    return result