import json


def load_unique_events(lines):
    seen = []
    events = []
    for line in lines:
        if not line.strip():
            continue
        item = json.loads(line)
        event_id = item["id"]
        if event_id not in seen:
            seen.append(event_id)
            events.append(item)
    return events
