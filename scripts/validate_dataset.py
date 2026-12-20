import json
import sys
from pathlib import Path

path = Path(sys.argv[1] if len(sys.argv) > 1 else "data/redx_dataset.jsonl")
if not path.exists():
    path = Path("data/redx_seed.jsonl")
if not path.exists():
    raise SystemExit(f"Dataset not found: {path}")

count = 0
errors = []
with path.open("r", encoding="utf-8") as f:
    for line_no, line in enumerate(f, 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
        except json.JSONDecodeError as exc:
            errors.append(f"line {line_no}: invalid JSON: {exc}")
            continue
        if not isinstance(row, dict):
            errors.append(f"line {line_no}: expected JSON object")
            continue
        for key in ("instruction", "output"):
            if not isinstance(row.get(key), str) or not row[key].strip():
                errors.append(f"line {line_no}: missing/empty string field '{key}'")
        count += 1

if errors:
    print("\n".join(errors[:50]))
    raise SystemExit(f"FAILED: {len(errors)} issue(s)")
if count == 0:
    raise SystemExit("FAILED: dataset is empty")
print(f"OK: {count} JSONL examples validated in {path}")
