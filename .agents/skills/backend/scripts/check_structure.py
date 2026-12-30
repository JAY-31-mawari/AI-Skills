import re, sys
from collections import defaultdict
from pathlib import Path
from common import files, is_test, line_of, finish

ROLES = ("module", "routes", "controller", "service", "repository", "schema", "types", "errors", "mapper", "client")

root = Path(sys.argv[1] if len(sys.argv) > 1 else "src")
problems, scanned, blocks = [], 0, defaultdict(list)
for path in files(root, {".ts", ".js"}):
    if is_test(path):
        continue
    scanned += 1
    text = path.read_text(errors="ignore")
    lines = text.splitlines()
    parts = path.relative_to(root).parts
    add = lambda line, message: problems.append((path, line, message))

    if re.fullmatch(r"(utils?|helpers?|common|misc|stuff)\.[tj]s", path.name):
        add(1, "vague file name; name it for what it does")
    if parts[0] == "modules" and len(parts) > 2 and path.stem != "index":
        if path.stem.split(".")[-1] not in ROLES:
            add(1, f"module files are <subject>.<role>.ts, role in {', '.join(ROLES)}")
    if parts[0] == "modules":
        for m in re.finditer(r"from\s+['\"](?:\.\./\.\./|@/modules/|\.\./)([\w-]+)/([\w./-]+)['\"]", text):
            target, rest = m.group(1), m.group(2)
            if target != parts[1] and (root / "modules" / target).is_dir() and rest != "index":
                add(line_of(text, m.start()), f"import module '{target}' through its index only")
    if path.name.endswith((".controller.ts", ".service.ts")):
        for m in re.finditer(r"from\s+['\"](mongodb|mongoose|pg|@supabase/supabase-js|@prisma/client)['\"]", text):
            add(line_of(text, m.start()), "database access belongs in a repository")
    if "config" not in parts:
        for m in re.finditer(r"process\.env\b", text):
            add(line_of(text, m.start()), "read environment variables only in config/")
    for m in re.finditer(r"catch\s*(\([^)]*\))?\s*\{\s*\}", text):
        add(line_of(text, m.start()), "empty catch hides failures")
    for m in re.finditer(r"\bconsole\.\w+\(", text):
        add(line_of(text, m.start()), "use the structured logger")
    if len(lines) > 250:
        add(1, "over 250 lines; split by responsibility")

    code = [(n + 1, l.strip()) for n, l in enumerate(lines) if len(l.strip()) > 3 and not l.strip().startswith(("import", "//"))]
    for i in range(len(code) - 7):
        blocks["\n".join(l for _, l in code[i:i + 8])].append((path, code[i][0]))

reported = set()
for places in blocks.values():
    if len(places) > 1:
        (first, a), (second, b) = places[0], places[1]
        if first != second and (first, second) not in reported:
            reported.add((first, second))
            problems.append((second, b, f"duplicates {first}:{a}; extract it"))
finish("backend", scanned, problems)
