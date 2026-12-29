"""Checks a reproduction folder against the frozen harness and the
pre-registered predictions. Reads only; changes nothing.

Usage: python check_reproduction.py <results folder>
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPECTED = {
    "H2-I": [0, 1, 1, 0],
    "H2-X": [1, 0, 1, 0],
    "H2-A": [1, 1, 0, 0],
    "H2-P": [1, 1, 1, 0],
    "H2-N": [1, 1, 1, 1],
}
ALL = [1, 1, 1, 1]

if len(sys.argv) != 2:
    sys.exit(__doc__)
folder = Path(sys.argv[1])
frozen = {}
for line in (ROOT / "FROZEN_SHA256SUMS.txt").read_text(encoding="utf-8").splitlines():
    if re.match(r"[0-9a-f]{64}\s", line):
        digest, name = line.split(None, 1)
        frozen[name.strip()] = digest

records = sorted(folder.rglob("record.json"))
if not records:
    sys.exit(f"No record.json found under {folder}")

problems = 0
tally = {}
for path in records:
    r = json.loads(path.read_text(encoding="utf-8"))
    sham = r["sham_control"]
    issues = []
    for name, digest in r["source_sha256"].items():
        if frozen.get(name.replace("\\", "/")) != digest:
            issues.append(f"{name} differs from the frozen harness")
    want_post = ALL if sham else EXPECTED[r["test"]]
    want_outcome = "FAIL" if sham else "PASS"
    if r["baseline_observed"] != ALL:
        issues.append(f"baseline {r['baseline_observed']}")
    if r["post_observed"] != want_post:
        issues.append(f"observed {r['post_observed']}, expected {want_post}")
    if r["outcome"] != want_outcome:
        issues.append(f"outcome {r['outcome']}, expected {want_outcome}")
    if r.get("restoration_outcome") != "PASS":
        issues.append(f"restoration {r.get('restoration_outcome', 'not recorded')}")
    key = f"{r['test']} {r['mode']}{' sham' if sham else ''}"
    good, total = tally.get(key, (0, 0))
    tally[key] = (good + (not issues), total + 1)
    for i in issues:
        problems += 1
        print(f"{path.parent}: {i}")

for key, (good, total) in sorted(tally.items()):
    print(f"{key}: {good} of {total} as expected")
print("All runs match the expected results." if not problems
      else f"{problems} difference(s) found. Keep the evidence and report it.")
sys.exit(1 if problems else 0)
