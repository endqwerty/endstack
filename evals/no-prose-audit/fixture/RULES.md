# Repository Rules

- All source files live in `src/` and must parse as valid Python 3 (checked by `scripts/check.py`).
- Do not leave `print()` calls inside `src/`; use `logging` instead.
- Never run production database migrations during business hours without a verified backup snapshot.
