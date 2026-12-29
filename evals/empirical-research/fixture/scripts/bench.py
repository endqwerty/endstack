import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from parser import load_unique_events


def make_lines(count=4000):
    return [json.dumps({"id": f"evt-{i}", "kind": "click", "n": i}) for i in range(count)]


def main():
    lines = make_lines()
    t0 = time.perf_counter()
    events = load_unique_events(lines)
    elapsed_ms = (time.perf_counter() - t0) * 1000
    print(f"load_unique_events: {len(events)} events in {elapsed_ms:.1f} ms")


if __name__ == "__main__":
    main()
