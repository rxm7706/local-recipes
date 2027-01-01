"""Sample every process of the given systemd user units; write one CSV row per process and one per tick."""
import os, sys, time, csv, re, signal
out, period, units = sys.argv[1], float(sys.argv[2]), sys.argv[3:]
base = f"/sys/fs/cgroup/user.slice/user-{os.getuid()}.slice/user@{os.getuid()}.service/app.slice/"
HZ = os.sysconf("SC_CLK_TCK"); stop = False
def end(*_):
    global stop; stop = True
signal.signal(signal.SIGTERM, end); signal.signal(signal.SIGINT, end)
procs = {}; ticks = open(out + ".ticks.csv", "w", buffering=1); tw = csv.writer(ticks)
tw.writerow(["t", "host_busy", "host_iowait"] + [f"{u}:{k}" for u in units for k in ("cpu_s", "mem_mb", "nproc", "nrun", "ndisk", "tickets")] + ["mem_avail_mb"])
def stat():
    v = [int(x) for x in open("/proc/stat").readline().split()[1:9]]; return sum(v), v[3], v[4]
def label(pid):
    try: a = open(f"/proc/{pid}/cmdline", "rb").read().decode("utf8", "replace").split("\0")
    except OSError: return ""
    return " ".join(a)[:400]
prev = stat(); seen = set(); idle_since = None
while not stop:
    t = time.time(); row = []; any_alive = False
    for u in units:
        cg = base + u + ".service"
        try:
            cpu = int(open(cg + "/cpu.stat").readline().split()[1]) / 1e6
            mem = int(open(cg + "/memory.current").read()) >> 20
            pids = [int(p) for p in open(cg + "/cgroup.procs").read().split()]; any_alive = True
        except OSError:
            row += ["", "", 0, 0, 0, 0]; continue
        nr = nd = nt = 0
        for p in pids:
            try: s = open(f"/proc/{p}/stat").read()
            except OSError: continue
            f = s[s.rindex(")") + 2:].split(); st = f[0]; nr += st == "R"; nd += st == "D"
            c = (int(f[11]) + int(f[12])) / HZ; cc = (int(f[13]) + int(f[14])) / HZ; k = (p, f[19])
            if k not in procs: procs[k] = [u, int(f[1]), t, t, c, cc, label(p), 0]
            q = procs[k]; q[3] = t; q[4] = c; q[5] = cc; q[7] += st == "R"
            nt += "tickets.py" in q[6]
        row += [round(cpu, 2), mem, len(pids), nr, nd, nt]
    now = stat(); d = now[0] - prev[0] or 1
    avail = next(int(l.split()[1]) >> 10 for l in open("/proc/meminfo") if l.startswith("MemAvailable"))
    tw.writerow([round(t, 2), round(1 - (now[1] - prev[1] + now[2] - prev[2]) / d, 3), round((now[2] - prev[2]) / d, 3)] + row + [avail]); prev = now
    if any_alive: seen.add(1); idle_since = None
    elif seen:
        idle_since = idle_since or t
        if t - idle_since > 5: break
    time.sleep(max(0, period - (time.time() - t)))
ticks.close()
with open(out + ".procs.csv", "w") as f:
    w = csv.writer(f); w.writerow(["unit", "pid", "ppid", "first", "last", "cpu_s", "child_cpu_s", "run_ticks", "cmd"])
    for (p, _), q in procs.items(): w.writerow([q[0], p, q[1], round(q[2], 2), round(q[3], 2), q[4], q[5], q[7], q[6]])
