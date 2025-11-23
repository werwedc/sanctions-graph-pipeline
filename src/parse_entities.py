import json
import os


def clean_timestamp(timestamp):
    if timestamp and "T" in timestamp:
        return timestamp.replace("T", " ")
    return timestamp

def parse_entities(filepath):
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"File {filepath} does not exist")
    
    with open(filepath, "r") as f:
        for line in f:
            try:
                record = json.loads(line)
                
                yield (
                    record.get("id"),
                    record.get("caption"),
                    record.get("schema"),
                    record.get("target", False),
                    clean_timestamp(record.get("first_seen")),
                    clean_timestamp(record.get("last_seen")),
                    clean_timestamp(record.get("last_change")),
                    json.dumps(record.get("properties"))
                )
            except json.JSONDecodeError as e:
                print(f"Error decoding JSON: {e}")
                continue


