"""python install.py /path/to/project  (never overwrites existing files)"""
import shutil
import sys
from pathlib import Path

source = Path(__file__).parent
target = Path(sys.argv[1]).resolve()
if not target.is_dir():
    sys.exit(f"not a folder: {target}")

for item in ["AGENTS.md", ".agents", "tools", ".github"]:
    path = source / item
    for file in [path] if path.is_file() else sorted(path.rglob("*")):
        if not file.is_file() or "__pycache__" in file.parts:
            continue
        destination = target / file.relative_to(source)
        if destination.exists():
            print(f"kept existing {destination.relative_to(target)}")
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(file, destination)
print("installed")
