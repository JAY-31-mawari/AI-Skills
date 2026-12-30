"""python run_task.py repo.zip "Add a wishlist"
python run_task.py repo.zip "Revamp checkout" --only product-build ui-design frontend
python run_task.py repo.zip "Add an endpoint" --without ui-design
"""
import argparse
import json
import sys
from pathlib import Path

import anthropic

ROOT = Path(__file__).parent
SKILLS = ROOT.parents[1] / ".agents" / "skills"
MAX_TURNS = 20

parser = argparse.ArgumentParser()
parser.add_argument("repo", type=Path)
parser.add_argument("task")
choice = parser.add_mutually_exclusive_group()
choice.add_argument("--only", nargs="+")
choice.add_argument("--without", nargs="+")
args = parser.parse_args()
repo_zip, task = args.repo, args.task
client = anthropic.Anthropic()
lock = json.loads((ROOT / "skills.lock.json").read_text())
installed = {name for name in lock if (SKILLS / name).is_dir()}
unknown = set(args.only or args.without or []) - installed
if unknown:
    parser.error(f"unknown skills: {', '.join(sorted(unknown))}")
selected = set(args.only) if args.only else installed - set(args.without or [])
skills = [{"type": "custom", **lock[name]} for name in sorted(selected)]

with repo_zip.open("rb") as handle:
    repo = client.files.upload(file=(repo_zip.name, handle, "application/zip"))

prompt = (
    f"{task}\n\nThe repository is the attached zip. Start with the product-build skill if available, apply every skill that matches "
    "without being asked, run their check scripts, and return the changes as a single git patch file."
)
messages = [{"role": "user", "content": [
    {"type": "text", "text": prompt},
    {"type": "container_upload", "file_id": repo.id},
]}]
container = {"skills": skills}

for _ in range(MAX_TURNS):
    with client.messages.stream(
        model="claude-opus-5-6",
        max_tokens=32000,
        system="Read AGENTS.md at the repository root first, then build the change end to end using the available skills.",
        container=container,
        messages=messages,
        tools=[{"type": "code_execution_20250825", "name": "code_execution"}],
    ) as stream:
        response = stream.get_final_message()
    for block in response.content:
        if block.type == "text":
            print(block.text)
        elif block.type == "bash_code_execution_tool_result" and block.content.type == "bash_code_execution_result":
            for output in block.content.content:
                name = Path(client.files.retrieve_metadata(output.file_id).filename).name
                client.files.download(output.file_id).write_to_file(name)
                print(f"saved {name}")
    if response.stop_reason != "pause_turn":
        break
    messages.append({"role": "assistant", "content": response.content})
    container = {"id": response.container.id, "skills": skills}

if response.stop_reason != "end_turn":
    sys.exit(f"incomplete run: {response.stop_reason}")
