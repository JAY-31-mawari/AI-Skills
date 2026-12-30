"""Upload or version every skill in skills/. Writes skills.lock.json with pinned versions."""
import json
from pathlib import Path

import anthropic
from anthropic.lib import files_from_dir

ROOT = Path(__file__).parent
SKILLS = ROOT.parents[1] / ".agents" / "skills"
LOCK = ROOT / "skills.lock.json"

client = anthropic.Anthropic()
lock = json.loads(LOCK.read_text()) if LOCK.exists() else {}

for folder in sorted(p for p in SKILLS.iterdir() if p.is_dir()):
    if folder.name in lock:
        skill_id = lock[folder.name]["skill_id"]
        version = client.skills.versions.create(skill_id=skill_id, files=files_from_dir(str(folder))).id
    else:
        skill = client.skills.create(files=files_from_dir(str(folder)))
        skill_id, version = skill.id, skill.latest_version_id
    lock[folder.name] = {"skill_id": skill_id, "version": version}
    LOCK.write_text(json.dumps(lock, indent=2))
    print(folder.name, skill_id, version)
