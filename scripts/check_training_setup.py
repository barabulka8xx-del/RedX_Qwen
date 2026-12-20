import json
from pathlib import Path

required = [
    Path("data/redx_dataset.jsonl"),
    Path("scripts/prepare_swift_dataset.py"),
    Path("kaggle/RedX_Qwen_LoRA.ipynb"),
]
for path in required:
    if not path.is_file():
        raise SystemExit(f"Missing required file: {path}")

with Path("kaggle/RedX_Qwen_LoRA.ipynb").open(encoding="utf-8") as f:
    notebook = json.load(f)
if notebook.get("nbformat") != 4 or not notebook.get("cells"):
    raise SystemExit("Invalid Kaggle notebook")
print("Training setup files and Kaggle notebook: OK")
