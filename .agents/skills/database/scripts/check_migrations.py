import re, sys
from common import files, line_of, finish

root = sys.argv[1] if len(sys.argv) > 1 else "supabase/migrations"
problems, scanned = [], 0
for path in files(root, {".sql"}):
    scanned += 1
    raw = path.read_text(errors="ignore")
    approved = "destructive-approved:" in raw
    text = re.sub(r"--[^\n]*", lambda m: " " * len(m.group(0)), raw)
    add = lambda m, message: problems.append((path, line_of(text, m.start()), message))
    flags = re.I

    created = {m.group(1).split(".")[-1].lower(): m for m in re.finditer(r"create\s+table\s+(?:if\s+not\s+exists\s+)?([\w.]+)", text, flags)}
    for table, m in created.items():
        if not re.search(rf"alter\s+table\s+(?:public\.)?{table}\s+enable\s+row\s+level\s+security", text, flags):
            add(m, f"table {table} has no row level security")
    for m in re.finditer(r"create\s+(?:unique\s+)?index\s+(concurrently\s+)?(?:if\s+not\s+exists\s+)?(?:\w+\s+)?on\s+([\w.]+)", text, flags):
        if not m.group(1) and m.group(2).split(".")[-1].lower() not in created:
            add(m, "index on an existing table must be CONCURRENTLY")
    for m in re.finditer(r"\b(drop\s+(table|column|schema)|truncate|delete\s+from\s+[\w.]+\s*;)", text, flags):
        if not approved:
            add(m, "destructive statement without a `-- destructive-approved: <who, why>` line")
    for m in re.finditer(r"add\s+column\s+[^;,]*not\s+null[^;,]*", text, flags):
        if "default" not in m.group(0).lower():
            add(m, "NOT NULL column without a default breaks existing rows")
    for m in re.finditer(r"\b(\w+)\s+[\w()]+[^,\n]*\breferences\b", text, flags):
        column = m.group(1)
        if not re.search(rf"(create\s+(unique\s+)?index[^;]*\(\s*{column}\b|primary\s+key\s*\(\s*{column}\b)", text, flags) and "primary key" not in m.group(0).lower():
            add(m, f"foreign key {column} has no index")
    for m in re.finditer(r"select\s+\*", text, flags):
        add(m, "list the columns")
finish("database", scanned, problems)
