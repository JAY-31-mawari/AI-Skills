import re, sys
from pathlib import Path

SKIP = {"node_modules", "dist", "build", ".next", "coverage", ".git", "vendor"}

def files(root, suffixes):
    for p in sorted(Path(root).rglob("*")):
        if p.is_file() and p.suffix in suffixes and not SKIP & set(p.relative_to(root).parts):
            yield p

def is_test(p):
    return bool(re.search(r"\.(test|spec)\.[tj]sx?$", p.name)) or "__tests__" in p.parts

def line_of(text, index):
    return text.count("\n", 0, index) + 1

def finish(name, scanned, problems):
    for path, line, message in problems:
        print(f"{path}:{line}: {message}")
    if not scanned:
        print(f"{name}: FAILED, nothing was scanned (wrong path?)")
        sys.exit(2)
    print(f"{name}: {'FAILED' if problems else 'PASSED'}, {scanned} files, {len(problems)} problems")
    sys.exit(1 if problems else 0)
