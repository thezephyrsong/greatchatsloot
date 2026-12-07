"""Write logs/index.json listing every CSV in logs/ (newest filename first).

The deploy workflow runs this automatically. Run it yourself to preview locally:
    python build_index.py && python -m http.server
"""
import csv, json
from pathlib import Path

logs = []
for p in sorted(Path("logs").glob("*.csv"), reverse=True):
    with open(p, newline="", encoding="utf-8-sig") as f:
        rows = sum(1 for _ in csv.DictReader(f))
    logs.append({"file": p.name, "name": p.stem, "rows": rows})

Path("logs/index.json").write_text(json.dumps({"logs": logs}, indent=1), encoding="utf-8")
print(f"Indexed {len(logs)} log(s)")
