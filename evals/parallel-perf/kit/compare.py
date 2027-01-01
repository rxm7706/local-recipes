"""compare.py RESULTS_A RESULTS_B : two result folders side by side (a machine against another, or before against after).

CPU-seconds fall when the code does less work. Wall time at the same commit shows the hardware.
"""
import json, re, statistics, sys
from pathlib import Path


def load(folder):
    folder = Path(folder); d = json.loads((folder / "runs.json").read_text()); m = json.loads((folder / "machine.json").read_text()); groups = {}
    for r in d["runs"]:
        groups.setdefault((re.sub(r"-r\d+$", "", r["tag"]), r["pr"] or "main"), []).append(r)
    return d, m, groups


(da, ma, ga), (db, mb, gb) = load(sys.argv[1]), load(sys.argv[2])
# Only the runs that both folders have: one that died on one machine is no difference in commits.
both = sorted(ga.keys() & gb.keys(), key=str)
if not both:
    sys.exit("The two folders have no run in common.")
if any(ma.get(k) != mb.get(k) for k in ("cpu", "threads", "power_profile")):
    commits = lambda g: [{(r["head"], r["base"]) for r in g[k]} for k in both]
    if commits(ga) != commits(gb):
        sys.exit("Both the machine and the commits differ, so no difference could be explained. Change one at a time.")
for name in ("cpu", "cores", "threads", "ghz_cap_now", "ghz_hardware_max", "power_profile", "ram_gb", "disk", "os"):
    print(f"{name:18}{str(ma.get(name)):46}{mb.get(name)}")
print(f"\n{'run':32}{'wall A':>8}{'wall B':>8}{'B/A':>7}{'CPU-s A':>10}{'CPU-s B':>10}{'B/A':>7}  red A, red B")
for k in both:
    mid = lambda g, f: statistics.median(r[f] for r in g[k]); w, x, c, d = mid(ga, "wall_s"), mid(gb, "wall_s"), mid(ga, "cpu_s"), mid(gb, "cpu_s")
    red = lambda g: f"{sum(bool(r['red']) for r in g[k])}/{len(g[k])}"
    print(f"{k[0] + ' ' + str(k[1]):32}{w:8.0f}{x:8.0f}{x / w:7.2f}{c:10.0f}{d:10.0f}{d / c:7.2f}  {red(ga)}, {red(gb)}")
missing = ga.keys() ^ gb.keys()
if missing:
    print("only in one folder:", ", ".join(sorted(f"{t} {p}" for t, p in missing)))
