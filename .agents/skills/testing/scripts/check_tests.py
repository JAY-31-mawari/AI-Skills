import json, re, sys
from pathlib import Path
from common import files, is_test, line_of, finish

MINIMUM = {"lines": 85, "branches": 80}
root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
problems, scanned = [], 0
sources = list(files(root, {".ts", ".tsx"}))
tests = [p for p in sources if is_test(p)]
tested = {re.sub(r"\.(test|spec)$", "", p.stem) for p in tests}

for path in sources:
    scanned += 1
    if not is_test(path) and path.name.endswith((".service.ts", ".controller.ts", ".repository.ts", ".mapper.ts")) and path.stem not in tested:
        problems.append((path, 1, "no test file"))

for path in tests:
    text = path.read_text(errors="ignore")
    add = lambda m, message: problems.append((path, line_of(text, m.start()), message))
    for m in re.finditer(r"\b(it|test|describe)\.(only|skip|todo)\b|\b(xit|xdescribe)\(", text):
        add(m, "focused or skipped test")
    for m in re.finditer(r"\bsetTimeout\(|\bsleep\(|waitForTimeout\(", text):
        add(m, "time-based wait makes tests flaky")
    if not re.search(r"\b(expect|assert)\b", text):
        problems.append((path, 1, "test file has no assertions"))

report = root / "coverage" / "coverage-summary.json"
if report.exists():
    total = json.loads(report.read_text())["total"]
    for metric, floor in MINIMUM.items():
        if total[metric]["pct"] < floor:
            problems.append((report, 1, f"{metric} coverage {total[metric]['pct']}% is below {floor}%"))
else:
    problems.append((report, 1, "no coverage report; run tests with the json-summary reporter"))
finish("testing", scanned, problems)
