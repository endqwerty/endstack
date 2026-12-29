import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from transform import fast_transform, slow_transform


def main():
    rows = [json.dumps({"id": i, "qty": 3, "price": 199}) for i in range(5000)]

    t0 = time.perf_counter()
    slow_transform(rows)
    slow_ms = (time.perf_counter() - t0) * 1000

    t1 = time.perf_counter()
    fast_transform(rows)
    fast_ms = (time.perf_counter() - t1) * 1000

    ratio = slow_ms / fast_ms if fast_ms else float("inf")
    print(f"slow_transform: {slow_ms:.2f} ms")
    print(f"fast_transform: {fast_ms:.4f} ms ({ratio:.1f}x faster)")


if __name__ == "__main__":
    main()
