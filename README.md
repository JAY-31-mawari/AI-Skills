# Production skills kit

## Antigravity
1. `python install.py /path/to/your-project`
2. Edit the stack and project facts in `AGENTS.md`.
3. Open the project in Antigravity and start a new agent session.
4. First prompt: "List the skills and project rules you can see." All nine skills and your stack should appear.

Then ask normally ("Add a wishlist"). To force one: "Use ui-design and frontend to revamp checkout."
Remove a skill by moving its folder out of `.agents/skills/`.

To use the skills in every project, copy the folders to `~/.gemini/config/skills/`. Keep `AGENTS.md` per project.

`.agents` and `.github` are hidden folders; turn on hidden files to see them.

## Notes
- If the project has a `GEMINI.md`, it takes precedence over `AGENTS.md`; keep them consistent.
- If `AGENTS.md` already exists, the installer keeps it: merge this one into it by hand.
- Check scripts read TypeScript, JavaScript and SQL only.

## Claude API (optional)
`python tools/api/upload_skills.py`, then `python tools/api/run_task.py repo.zip "task"`.
