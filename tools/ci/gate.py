"""Runs the check of every installed skill. A removed skill is reported, not silently ignored."""
import json
import subprocess
import sys
from pathlib import Path

config = json.loads(Path(__file__).with_name("gate.config.json").read_text())
failed = False
for skill, check in config.items():
    script = Path(".agents/skills") / skill / "scripts" / check["script"]
    if not script.exists():
        print(f"SKIPPED {skill}: not installed")
        continue
    failed |= subprocess.run([sys.executable, str(script), check["path"]]).returncode != 0
sys.exit(1 if failed else 0)
