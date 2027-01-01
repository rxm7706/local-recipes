"""Turn raw run files into results.

collect.py one RUNS TAG WORK CLONE...           copy each clone's journal row, print a short summary
collect.py all RUNS LABEL OUT INPUTS            write OUT/{machine,runs}.json and OUT/summary.md
Lane names, times and exit states only: no log text, host name or home path leaves RUNS.
"""
import csv, json, statistics, sys, tomllib
from datetime import datetime
from pathlib import Path


def journal(runs, tag, work, clone):
    """The row this run wrote. An older row in the same file belongs to another run."""
    path, start = work / f"clone-{clone}/.steward/preflight-runs.jsonl", float((runs / f"{tag}-{clone}.start").read_text())
    rows = [json.loads(l) for l in path.read_text().splitlines()] if path.exists() else []
    rows = [r for r in rows if r.get("lanes") and datetime.fromisoformat(r["started_at"]).timestamp() >= start]
    if not rows:
        sys.exit(f"{tag}-{clone} wrote no journal row, so {tag} has no result; see {tag}-{clone}.log in {runs}")
    return rows[-1]


def host(runs, tag):
    """Cores the measured units used, cores anything else used, and the share of time the CPU was full."""
    path = runs / f"{tag}.ticks.csv"
    rows = list(csv.DictReader(open(path))) if path.exists() else []
    cols = [c for c in rows[0] if c.endswith(":cpu_s")] if rows else []
    rows = [r for r in rows if any(r[c] for c in cols)]
    if len(rows) < 2:
        return None
    span = float(rows[-1]["t"]) - float(rows[0]["t"])
    cpu = sum(max(float(r[c]) for r in rows if r[c]) - min(float(r[c]) for r in rows if r[c]) for c in cols)
    busy = statistics.mean(float(r["host_busy"]) for r in rows)
    return {"unit_cores": round(cpu / span, 1), "busy_share": round(busy, 3), "full_share": round(sum(float(r["host_busy"]) > .95 for r in rows) / len(rows), 2),
            "least_free_gb": round(min(float(r["mem_avail_mb"]) for r in rows) / 1024, 1)}


def one(runs, tag, clone):
    get = lambda ext: (runs / f"{tag}-{clone}.{ext}").read_text().split()
    r = json.loads((runs / f"{tag}-{clone}.journal.json").read_text()); head, base = get("sha")[:2]
    lanes = [{"lane": f"{l['task']}@{l['environment']}", "status": l["status"], "start_s": round(l.get("start_offset") or 0), "wall_s": round(l["seconds"], 1),
              "cpu_s": round(l.get("cpu_seconds") or 0, 1), "workers": l.get("xdist_workers")} for l in r["lanes"] if l.get("status") in ("ok", "red")]
    return {"tag": tag, "clone": clone, "head": head, "base": base, "scope": r.get("mode") or r.get("scope"), "jobs": r["jobs"], "exit": int(get("rc")[0]),
            "wall_s": round(float(get("end")[0]) - float(get("start")[0])), "cpu_s": round(sum(l["cpu_s"] for l in lanes)), "peak_gb": round(int(get("mempeak")[0]) / 2**30, 1),
            "red": [l["lane"] for l in lanes if l["status"] == "red"], "lanes": lanes}


def main():
    what, runs = sys.argv[1], Path(sys.argv[2])
    if what == "one":
        tag, work = sys.argv[3], Path(sys.argv[4])
        # Every clone's row is read before the first is saved: an experiment with one dead run has no result.
        for c, row in [(c, journal(runs, tag, work, c)) for c in sys.argv[5:]]:
            (runs / f"{tag}-{c}.journal.json").write_text(json.dumps(row)); r = one(runs, tag, c)
            print(f"{tag}-{c}: {r['wall_s']} s wall, {r['cpu_s']} CPU-s, {r['peak_gb']} GB, {len(r['lanes'])} lanes, red: {r['red'] or 'none'}")
        return
    label, out, inputs = sys.argv[3], Path(sys.argv[4]), tomllib.load(open(sys.argv[5], "rb"))
    if (out / "runs.json").exists():
        sys.exit(f"{out} already holds results; they are not overwritten")
    out.mkdir(parents=True, exist_ok=True); prs = {p["head"]: p["number"] for p in inputs["pr"]}; rows = []; hosts = {}
    for f in sorted(runs.glob("*.journal.json")):
        tag, clone = f.name[: -len(".journal.json")].rsplit("-", 1)
        if tag.startswith("warm"):
            continue
        r = one(runs, tag, clone); r["pr"] = prs.get(r["head"]); rows.append(r); hosts[tag] = host(runs, tag)
    machines = [json.loads(f.read_text()) for f in sorted(runs.glob("*.machine.json"))]
    if machines:
        m = machines[0] | {"label": label}; modes = sorted({str(x.get("power_profile")) for x in machines})
        if len(modes) > 1:  # no longer one machine: compare.py must not take it for either mode
            m["power_profile"] = "changed: " + ", ".join(modes)
        (out / "machine.json").write_text(json.dumps(m, indent=2) + "\n")
    (out / "runs.json").write_text(json.dumps({"round": inputs["round"], "label": label, "host": hosts, "runs": rows}, indent=1) + "\n")
    text = [f"# {label}, round {inputs['round']}", "", "| Run | What ran | Wall s | CPU-s | Peak GB | Red lanes |", "| --- | --- | --- | --- | --- | --- |"]
    text += [f"| {r['tag']} | {'PR ' + str(r['pr']) if r['pr'] else 'main ' + r['clone']} | {r['wall_s']} | {r['cpu_s']} | {r['peak_gb']} | {', '.join(x.split('@')[0] for x in r['red']) or 'none'} |" for r in rows]
    dead = [f.stem for f in sorted(runs.glob("*.sha")) if not f.with_name(f.stem + ".journal.json").exists()]
    if dead:
        text += ["", f"No result, the run died: {', '.join(dead)}"]
    skipped = runs / "skipped"
    if skipped.exists():
        text += ["", *dict.fromkeys(skipped.read_text().splitlines())]
    (out / "summary.md").write_text("\n".join(text) + "\n"); print("\n".join(text))


main()
