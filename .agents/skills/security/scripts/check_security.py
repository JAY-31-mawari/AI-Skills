import re, sys
from common import files, is_test, line_of, finish

RULES = [
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key in source"),
    (r"\b(AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35}|sk-[A-Za-z0-9_-]{20,}|gh[pousr]_[A-Za-z0-9]{30,})", "API key in source"),
    (r"(mongodb(\+srv)?|postgres(ql)?)://[^\s:'\"]+:[^\s@'\"$<{]+@", "database password in connection string"),
    (r"(?i)\b(secret|password|api_?key|token)\b\s*[:=]\s*['\"][^'\"\s]{8,}['\"]", "hard-coded credential"),
    (r"\beval\(|new Function\(", "dynamic code execution"),
    (r"\.(query|raw|execute)\(\s*`[^`]*\$\{", "string-built SQL; use parameters"),
    (r"\.(find|findOne|updateOne|deleteOne)\(\s*req\.(body|query)\b", "request object passed into a query (NoSQL injection)"),
    (r"origin\s*:\s*['\"]\*['\"]|origin\s*:\s*true\b", "CORS open to every origin"),
    (r"\bjwt\.decode\(", "decode does not verify the signature"),
    (r"(VITE|NEXT_PUBLIC|REACT_APP)_\w*(SECRET|SERVICE_ROLE|PRIVATE)", "secret exposed to the browser bundle"),
    (r"rejectUnauthorized\s*:\s*false", "TLS verification disabled"),
]

root = sys.argv[1] if len(sys.argv) > 1 else "."
problems, scanned = [], 0
for path in files(root, {".ts", ".tsx", ".js", ".jsx", ".json", ".yml", ".yaml", ".sql"}):
    if is_test(path) or path.name.endswith("lock.json") or path.name.endswith("-lock.yaml"):
        continue
    scanned += 1
    text = path.read_text(errors="ignore")
    for pattern, message in RULES:
        for m in re.finditer(pattern, text):
            problems.append((path, line_of(text, m.start()), message))
finish("security", scanned, problems)
