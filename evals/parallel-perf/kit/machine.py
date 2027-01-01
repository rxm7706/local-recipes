"""Record what this machine is, as JSON. No host name, user name or home path is written."""
import json, os, platform, shutil, subprocess, sys
from pathlib import Path


def sh(*args):
    try:
        done = subprocess.run(args, capture_output=True, text=True, timeout=20, env=os.environ | {"LC_ALL": "C"})
        return done.stdout.strip() or None
    except (OSError, subprocess.TimeoutExpired):
        return None


def read(path):
    try:
        return Path(path).read_text().strip()
    except OSError:
        return None


def linux():
    cpu = "/sys/devices/system/cpu/cpu0/cpufreq/"
    model = next((l.split(":", 1)[1].strip() for l in (read("/proc/cpuinfo") or "").splitlines() if l.startswith("model name")), None)
    lscpu = {l.split(":", 1)[0].strip(): l.split(":", 1)[1].strip() for l in (sh("lscpu") or "").splitlines() if ":" in l}
    mem = int(next(l.split()[1] for l in read("/proc/meminfo").splitlines() if l.startswith("MemTotal"))) / 2**20
    src = sh("findmnt", "-no", "SOURCE,FSTYPE", "-T", str(Path.home()))
    disk = (src or "").split()[0].rsplit("/", 1)[-1] if src else ""
    parent = sh("lsblk", "-no", "PKNAME", f"/dev/{disk}") if disk else None
    khz = lambda name: round(int(read(cpu + name)) / 1e6, 2) if read(cpu + name) else None
    return {
        "cpu": model, "cores": int(lscpu.get("Core(s) per socket", 0)) * int(lscpu.get("Socket(s)", 1) or 1),
        "ghz_cap_now": khz("cpuinfo_max_freq"), "ghz_hardware_max": khz("amd_pstate_max_freq") or khz("cpuinfo_max_freq"),
        "governor": read(cpu + "scaling_governor"), "energy_preference": read(cpu + "energy_performance_preference"),
        "power_profile": sh("powerprofilesctl", "get"),
        "on_mains": next((read(p / "online") == "1" for p in Path("/sys/class/power_supply").glob("A*") if (p / "online").exists()), None),
        "ram_gb": round(mem), "disk": sh("lsblk", "-dno", "MODEL", f"/dev/{(parent or '').splitlines()[0] if parent else disk}"),
        "home_filesystem": (src or "").split()[-1] if src else None,
        "tmp_filesystem": sh("findmnt", "-no", "FSTYPE", "-T", "/tmp"),
        "os": next((l.split("=", 1)[1].strip('"') for l in (read("/etc/os-release") or "").splitlines() if l.startswith("PRETTY_NAME")), None),
    }


def mac():
    ctl = lambda key: sh("sysctl", "-n", key)
    return {"cpu": ctl("machdep.cpu.brand_string"), "cores": int(ctl("hw.physicalcpu") or 0), "ram_gb": round(int(ctl("hw.memsize") or 0) / 2**30),
            "power_profile": sh("pmset", "-g", "custom"), "os": f"macOS {platform.mac_ver()[0]}"}


out = {"label": sys.argv[1], "platform": f"{platform.system().lower()}-{platform.machine()}", "threads": os.cpu_count(), "kernel": platform.release(),
       "pixi": sh("pixi", "--version"), "git": sh("git", "--version"), "home_free_gb": round(shutil.disk_usage(Path.home()).free / 2**30)}
out.update(mac() if sys.platform == "darwin" else linux())
print(json.dumps(out, indent=2))
