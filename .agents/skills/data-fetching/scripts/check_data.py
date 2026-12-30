import re, sys
from common import files, is_test, line_of, finish

root = sys.argv[1] if len(sys.argv) > 1 else "src"
problems, scanned = [], 0
for path in files(root, {".ts", ".tsx"}):
    if is_test(path):
        continue
    scanned += 1
    text = path.read_text(errors="ignore")
    parts = set(path.relative_to(root).parts)
    add = lambda m, message: problems.append((path, line_of(text, m.start()), message))
    if not parts & {"api", "lib", "platform", "modules"} and path.name != "api-client.ts":
        for m in re.finditer(r"\bfetch\(|\baxios[.(]", text):
            add(m, "call the API through the api layer")
    if path.suffix == ".tsx":
        for m in re.finditer(r"new QueryClient\(", text):
            add(m, "create the QueryClient once, outside components")
    for m in re.finditer(r"staleTime\s*:\s*0\b", text):
        add(m, "staleTime 0 refetches constantly; justify or raise it")
    for m in re.finditer(r"invalidateQueries\(\s*\)", text):
        add(m, "invalidate specific keys, not everything")
finish("data", scanned, problems)
