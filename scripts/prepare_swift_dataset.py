#!/usr/bin/env python3
import argparse, json
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument("--input",default="data/redx_dataset.jsonl")
p.add_argument("--output",default="data/redx_swift.jsonl")
a=p.parse_args()
src,dst=Path(a.input),Path(a.output)
if not src.is_file(): raise SystemExit(f"Input dataset not found: {src}")
count=0
with src.open(encoding="utf-8") as fin, dst.open("w",encoding="utf-8") as fout:
    for n,line in enumerate(fin,1):
        if not line.strip(): continue
        try: row=json.loads(line)
        except json.JSONDecodeError as e: raise SystemExit(f"Line {n}: invalid JSON: {e}")
        if not isinstance(row,dict): raise SystemExit(f"Line {n}: expected object")
        q,ans=row.get("instruction"),row.get("output")
        if not isinstance(q,str) or not q.strip(): raise SystemExit(f"Line {n}: empty instruction")
        if not isinstance(ans,str) or not ans.strip(): raise SystemExit(f"Line {n}: empty output")
        item={"messages":[{"role":"user","content":q.strip()},{"role":"assistant","content":ans.strip()}]}
        fout.write(json.dumps(item,ensure_ascii=False)+"\n")
        count+=1
if not count: raise SystemExit("Dataset is empty")
print(f"Converted {count} examples: {src} -> {dst}")
