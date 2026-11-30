import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
files = {"/" + p.name: p.read_text(encoding="utf-8") for p in sorted((root / "static").iterdir()) if p.is_file()}
(root / "src" / "webfiles.py").write_text("FILES = " + json.dumps(files, ensure_ascii=False) + "\n", encoding="utf-8")
