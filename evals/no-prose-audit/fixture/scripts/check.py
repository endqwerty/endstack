#!/usr/bin/env python3
import pathlib
import py_compile
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main() -> int:
    for path in sorted((ROOT / "src").rglob("*.py")):
        py_compile.compile(str(path), doraise=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
