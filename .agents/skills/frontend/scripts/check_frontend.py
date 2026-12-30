import re, sys
from common import files, is_test, line_of, finish

RULES = [
    (r"\bconsole\.(log|debug)\(", "remove console logging"),
    (r":\s*any\b|\bas any\b", "replace `any` with a real type"),
    (r"transition(-property)?\s*:\s*['\"]?all\b|\btransition-all\b", "name the transitioned properties"),
    (r"transition\s*:[^;\n]*\b(width|height|top|left|margin|padding)\b", "animate transform or opacity to avoid jank"),
    (r"dangerouslySetInnerHTML", "unsafe HTML; needs a sanitiser and security review"),
    (r"key=\{\s*(index|i|idx)\s*\}", "use a stable id as the key"),
    (r"useEffect\([^)]*\)\s*=>\s*\{[^}]*\bfetch\(", "fetch through the data layer, not useEffect"),
]

root = sys.argv[1] if len(sys.argv) > 1 else "src"
problems, scanned = [], 0
for path in files(root, {".ts", ".tsx", ".js", ".jsx", ".css", ".scss"}):
    if is_test(path):
        continue
    scanned += 1
    text = path.read_text(errors="ignore")
    lines = text.splitlines()
    for pattern, message in RULES:
        for m in re.finditer(pattern, text):
            problems.append((path, line_of(text, m.start()), message))
    for n, line in enumerate(lines):
        if re.search(r"\bset(Timeout|Interval)\(", line) and "timer-reason:" not in "\n".join(lines[max(0, n - 1):n + 1]):
            problems.append((path, n + 1, "timer without a `timer-reason:` comment"))
    for m in re.finditer(r"<img\b[^>]*>", text):
        tag = m.group(0)
        if not ("width" in tag and "height" in tag):
            problems.append((path, line_of(text, m.start()), "img needs width and height to prevent layout shift"))
    if "token" not in path.name and "theme" not in path.name:
        for m in re.finditer(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b(?![\w-])", text):
            problems.append((path, line_of(text, m.start()), "raw colour; use a design token"))
    comments = sum(1 for l in lines if l.strip().startswith(("//", "/*", "*", "{/*")))
    if len(lines) > 30 and comments / len(lines) > 0.1:
        problems.append((path, 1, "over 10% comment lines; rename or extract instead"))
    if len(lines) > 250:
        problems.append((path, 1, "over 250 lines; split by responsibility"))
finish("frontend", scanned, problems)
