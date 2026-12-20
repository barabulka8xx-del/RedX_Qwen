import json
from pathlib import Path

required=[Path("data/redx_dataset.jsonl"),Path("scripts/prepare_swift_dataset.py"),Path("kaggle/RedX_Qwen_LoRA.ipynb")]
for path in required:
    if not path.is_file(): raise SystemExit(f"Missing required file: {path}")
with Path("kaggle/RedX_Qwen_LoRA.ipynb").open(encoding="utf-8") as f: notebook=json.load(f)
if notebook.get("nbformat")!=4 or not notebook.get("cells"): raise SystemExit("Invalid Kaggle notebook")
for i,cell in enumerate(notebook["cells"]):
    if cell.get("cell_type")=="code":
        source="".join(cell.get("source",[]))
        compile(source,f"notebook-cell-{i}","exec")
print("Training files, notebook JSON, and Python cells: OK")
