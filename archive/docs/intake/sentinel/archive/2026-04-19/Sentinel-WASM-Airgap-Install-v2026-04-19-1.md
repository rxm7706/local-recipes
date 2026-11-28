# Sentinel — WASM Airgap Install Addendum

> **Date:** 2026-04-19 · **Revision:** `wasm-airgap-install-2026-04-19-1`
> **Companion to:**
> - `Sentinel-WASM-Analysis-v2026-04-19-1.md` (hybrid WASM baseline)
> - `Sentinel-WASM-AllLocal-Addendum-v2026-04-19-1.md` (all-local, web-llm everywhere)
> **Purpose:** pin the **install + release engineering** story for the all-local airgap WASM build. Split bundle architecture, a versioned `models.lock.json`, fetch/verify scripts, pixi tasks, and internal-mirror setup notes. Weights stay sneakernet-only; everything else stays on pixi/npm channels you already trust.

---

## 0. Executive summary

**Constraint recap.** PyPI and conda-forge do not ship LLM weights. npm does not ship LLM weights. Pixi drives both; pixi still cannot give you weights. **Engines are installable via pixi/npm; weights must be sourced separately and checksum-pinned.**

**Answer.** Split the airgap bundle into two artifacts with independent cadences:

- **App bundle** (~50 MB) — built with pixi + npm from lockfiles; refreshed every release.
- **Models bundle** (3–25 GB) — built by fetching weights from an internal mirror, pinned via `models.lock.json`, signed with cosign; refreshed only when model pins change.

Run an **internal weight mirror** (Artifactory / Nexus / plain HTTPS) on the connected side of your perimeter. Seed it once by hand from Hugging Face / MLC's CDN; from then on, the build host and the mirror are the only places that touch the public internet. Airgapped hosts never do.

This keeps every CI, dev-loop, and airgap-install step inside pixi-native tooling except the weight fetch, which is reduced to "HTTP GET from one URL you control, verified against one committed manifest."

---

## 1. Release artifacts

### 1.1 The two bundles

```
sentinel-wasm-app-<version>.tar.zst          # ~50 MB — built from pixi + npm
  app/
    index.html
    assets/…                                 # JS, WASM, CSS, kernels, workers
    sw.js                                    # cache-only service worker
  manifest.app.json                          # SHA256 per file
  manifest.app.sig                           # cosign signature
  cosign.pub
  INSTALL.md
  CHANGELOG.md

sentinel-wasm-models-<set>.tar.zst           # 3–25 GB — fetched + verified separately
  models/
    Qwen2.5-1.5B-Instruct-q4f16/             # web-llm MLC bundle
      mlc-chat-config.json
      ndarray-cache.json
      params_shard_*.bin
      tokenizer.json
    Qwen2.5-7B-Instruct-q4f16/
    Qwen2.5-14B-Instruct-q4f16/
    Qwen2.5-Coder-7B-Instruct-q4f16/
    Phi-3-mini-4k-instruct-q4f16/
    Phi-3-medium-4k-instruct-q4f16/
    bge-small-en-v1.5/                       # transformers.js
    pii-detection-small/
  models.lock.json                           # the pin file (below)
  manifest.models.json                       # SHA256 per file in models/
  manifest.models.sig                        # cosign signature
  LICENSES/                                  # full text per model
  NOTICE
```

**`<version>`** is the app semver. **`<set>`** is an opaque set-id (e.g. `std-2026-04-19-1`) so multiple model bundles can coexist on one airgapped host without filename collisions.

### 1.2 Flavors

Flavors select which subset of models ships in the models bundle:

| Flavor     | Models                                                                                                 | Bundle size |
| ---------- | ------------------------------------------------------------------------------------------------------ | ----------- |
| `slim`     | Qwen2.5-1.5B · Phi-3-mini · bge-small · pii-detection                                                   | ~3 GB       |
| `standard` | slim + Phi-3-medium · Qwen2.5-7B · Qwen2.5-Coder-7B                                                     | ~14 GB      |
| `heavy`    | standard + Qwen2.5-14B · Llama-3.1-8B · DeepSeek-Coder-V2-Lite                                          | ~25 GB      |
| `xl`       | heavy + Qwen2.5-32B-Instruct (q4f16)                                                                    | ~40 GB      |

Flavor is a CI matrix dimension, not a runtime toggle. The app bundle is flavor-agnostic; at boot it reads `models/models.lock.json` and lights up whichever routes resolve.

### 1.3 Pairing rule

App version N is compatible with any models set whose `compat_range` includes N. Enforced at boot:

```ts
if (!semverSatisfies(APP_VERSION, modelsLock.compat_range)) {
  showError("incompatible models bundle; need app within " + modelsLock.compat_range);
  halt();
}
```

The `compat_range` lives in `models.lock.json` (§2.1). This lets you refresh the app bundle without re-sneakernet'ing weights for every bugfix.

---

## 2. `models.lock.json` — the pin file

Single source of truth for what weights ship and where they came from. Committed to the repo. Reviewed like `pixi.lock`.

### 2.1 Schema

```jsonc
{
  "$schema": "https://sentinel.local/schema/models-lock.v1.json",
  "version": 1,
  "set_id": "std-2026-04-19-1",
  "flavor": "standard",
  "compat_range": ">=0.7.0 <0.9.0",
  "generated_at": "2026-04-19T09:00:00Z",
  "mirror": "https://mirror.internal/sentinel-models",
  "models": [
    {
      "id": "Qwen2.5-7B-Instruct-q4f16",
      "role_hints": ["analyst"],
      "runtime": "web-llm",
      "family": "qwen2.5",
      "params_b": 7,
      "quant": "q4f16_1",
      "context_max": 8192,
      "license": { "spdx": "Apache-2.0", "notice_file": "LICENSES/Apache-2.0-Qwen2.5.txt" },
      "source": {
        "upstream": "https://huggingface.co/mlc-ai/Qwen2.5-7B-Instruct-q4f16_1-MLC",
        "upstream_rev": "refs/tags/v0.2.34",
        "mirror_path": "web-llm/Qwen2.5-7B-Instruct-q4f16_1-MLC/v0.2.34/"
      },
      "files": [
        { "path": "Qwen2.5-7B-Instruct-q4f16/mlc-chat-config.json",  "bytes": 3812,     "sha256": "…" },
        { "path": "Qwen2.5-7B-Instruct-q4f16/ndarray-cache.json",    "bytes": 912447,   "sha256": "…" },
        { "path": "Qwen2.5-7B-Instruct-q4f16/tokenizer.json",        "bytes": 1842166,  "sha256": "…" },
        { "path": "Qwen2.5-7B-Instruct-q4f16/params_shard_0.bin",    "bytes": 536870912,"sha256": "…" }
        // … one entry per shard
      ],
      "bundle_sha256": "…"
    },
    {
      "id": "Qwen2.5-Coder-7B-Instruct-q4f16",
      "role_hints": ["developer"],
      "runtime": "web-llm",
      "family": "qwen2.5-coder",
      "params_b": 7,
      "quant": "q4f16_1",
      "context_max": 16384,
      "license": { "spdx": "Apache-2.0", "notice_file": "LICENSES/Apache-2.0-Qwen2.5-Coder.txt" },
      "source": {
        "upstream": "https://huggingface.co/mlc-ai/Qwen2.5-Coder-7B-Instruct-q4f16_1-MLC",
        "upstream_rev": "refs/tags/v0.1.12",
        "mirror_path": "web-llm/Qwen2.5-Coder-7B-Instruct-q4f16_1-MLC/v0.1.12/"
      },
      "files": [ /* … */ ],
      "bundle_sha256": "…"
    },
    {
      "id": "bge-small-en-v1.5",
      "role_hints": ["embeddings"],
      "runtime": "transformers.js",
      "family": "bge",
      "quant": "fp32",
      "license": { "spdx": "MIT", "notice_file": "LICENSES/MIT-BAAI-BGE.txt" },
      "source": {
        "upstream": "https://huggingface.co/Xenova/bge-small-en-v1.5",
        "upstream_rev": "main@<commit-sha>",
        "mirror_path": "transformers-js/bge-small-en-v1.5/<commit-sha>/"
      },
      "files": [ /* … */ ],
      "bundle_sha256": "…"
    }
  ]
}
```

### 2.2 What each field is for

- `set_id` — opaque identifier that follows the models bundle wherever it goes; stamped on traces/lineage for replay (extends §30 of the main spec).
- `compat_range` — semver range of app versions that can load this set.
- `mirror` — the internal HTTPS origin the fetch script consults. Never HF in prod builds.
- `runtime` — selects loader: `web-llm`, `transformers.js`, `onnxruntime-web`.
- `role_hints` — defaults the router uses if no user override exists.
- `source.upstream` / `upstream_rev` — provenance. Not used at runtime; needed for audits and re-seeding a fresh mirror.
- `files[*].sha256` — the enforcement root. Every file on disk at install time must match.
- `bundle_sha256` — SHA256 over the concatenation of sorted (path, sha256) entries for a model. Acts as a stable "model pin" that `docs/adrs/models/pins.yml` can reference (§7).

### 2.3 Enforcement points

1. **Build time:** `web-models-verify` refuses to proceed on any mismatch.
2. **Publish time:** `models.lock.json` is signed into `manifest.models.sig` via cosign.
3. **Install time (on airgap host):** verifier checks cosign sig, then reads the manifest, then confirms every file's SHA256. Refuses to proceed on any failure.
4. **Boot time:** the app reads `models/models.lock.json`, spot-checks one random shard per model, and refuses to light up a role whose model fails.

---

## 3. Internal mirror — one-time setup

You need one HTTPS origin inside your build perimeter that holds the upstream weight files. Four acceptable forms; pick the one your org already runs.

### 3.1 Form A — plain HTTPS with directory indexes

- nginx or Caddy serving a disk mount.
- URL layout mirrors `mirror_path` in the lockfile.
- Access control: mTLS or IP allow-list for the build host.
- Backup: filesystem snapshots.

Simplest. Works.

### 3.2 Form B — Artifactory or Nexus as a generic repo

- Each model bundle is an artifact; upload is a one-liner per model release.
- Provides ACL, audit log, retention policy, and metadata search out of the box.
- Same URL shape as Form A via the generic-repo path.

Recommended if you already run either.

### 3.3 Form C — MinIO / S3-compatible bucket

- Since the server build already uses MinIO (ADR-013 in the main spec), reuse it with a dedicated `sentinel-model-mirror` bucket.
- Enable object versioning; lock on write once verified.
- Presign URLs for the build host; public-read disabled.

Best fit if you're all-in on the S3 abstraction already.

### 3.4 Form D — On-disk submodule (air-only builds)

- Keep weights in an LFS-tracked submodule on an internal Git server.
- Build host clones the submodule at build time.
- Only attractive if you genuinely cannot run an HTTPS origin.

Works. Not recommended — Git LFS on 20 GB files is unpleasant.

### 3.5 Seeding the mirror

One-time process, documented as a runbook:

1. On a clean machine with internet access:
   ```
   pixi run mirror-seed --from-lockfile models.lock.json --cache-dir /tmp/mirror-cache
   ```
   Downloads every file, verifies SHA256 against the lockfile, fails hard on mismatch.
2. Upload `/tmp/mirror-cache/` to the internal mirror, preserving the `mirror_path` layout.
3. Re-run the verify step from within the build perimeter to confirm reachability.

Repeat when model pins change (typically once a quarter).

---

## 4. Scripts

All three scripts live under `scripts/` and are pure Python, with the pinned-`httpx` + `tqdm` deps you already have via pixi.

### 4.1 `scripts/fetch_models.py`

```python
#!/usr/bin/env python3
"""Fetch weight files listed in models.lock.json from the internal mirror."""
from __future__ import annotations
import argparse, hashlib, json, pathlib, sys
from concurrent.futures import ThreadPoolExecutor, as_completed
import httpx
from tqdm import tqdm

def sha256_file(path: pathlib.Path, chunk: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(chunk), b""):
            h.update(block)
    return h.hexdigest()

def fetch(client: httpx.Client, mirror: str, entry: dict, out_dir: pathlib.Path) -> None:
    rel   = entry["path"]
    url   = f"{mirror.rstrip('/')}/{rel}"
    dest  = out_dir / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists() and sha256_file(dest) == entry["sha256"]:
        return
    with client.stream("GET", url, timeout=None) as r:
        r.raise_for_status()
        total = int(r.headers.get("content-length", "0")) or None
        with dest.open("wb") as f, tqdm(total=total, unit="B", unit_scale=True, desc=rel) as bar:
            for chunk in r.iter_bytes(1 << 20):
                f.write(chunk)
                bar.update(len(chunk))
    got = sha256_file(dest)
    if got != entry["sha256"]:
        dest.unlink(missing_ok=True)
        raise RuntimeError(f"sha256 mismatch for {rel}: got {got}, want {entry['sha256']}")

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--out", default="bundle/models")
    ap.add_argument("--jobs", type=int, default=4)
    args = ap.parse_args()

    lock = json.loads(pathlib.Path(args.manifest).read_text())
    mirror = lock["mirror"]
    out_dir = pathlib.Path(args.out); out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "models.lock.json").write_text(json.dumps(lock, indent=2))

    files = [f for m in lock["models"] for f in m["files"]]
    with httpx.Client(http2=True) as client, ThreadPoolExecutor(max_workers=args.jobs) as pool:
        futs = [pool.submit(fetch, client, mirror, f, out_dir) for f in files]
        for fut in as_completed(futs):
            fut.result()
    print(f"fetched {len(files)} files OK")
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

### 4.2 `scripts/verify_models.py`

```python
#!/usr/bin/env python3
"""Verify every file in a models bundle matches models.lock.json."""
from __future__ import annotations
import argparse, hashlib, json, pathlib, sys

def sha256_file(path: pathlib.Path, chunk: int = 1 << 20) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(chunk), b""):
            h.update(block)
    return h.hexdigest()

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--root", default="bundle/models")
    args = ap.parse_args()

    lock = json.loads(pathlib.Path(args.manifest).read_text())
    root = pathlib.Path(args.root)
    bad = 0
    for m in lock["models"]:
        for f in m["files"]:
            p = root / f["path"]
            if not p.exists():
                print(f"MISSING {f['path']}"); bad += 1; continue
            got = sha256_file(p)
            if got != f["sha256"]:
                print(f"MISMATCH {f['path']}: {got} != {f['sha256']}"); bad += 1
    if bad:
        print(f"{bad} problem(s)"); return 1
    print("all files verified OK"); return 0

if __name__ == "__main__":
    sys.exit(main())
```

### 4.3 `scripts/bundle_wasm.py`

```python
#!/usr/bin/env python3
"""Assemble the split bundles (app + models) with manifests and cosign sigs."""
from __future__ import annotations
import argparse, hashlib, json, pathlib, subprocess, sys, tarfile, tempfile

def sha256_file(p: pathlib.Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()

def write_manifest(root: pathlib.Path, out: pathlib.Path) -> None:
    entries = []
    for p in sorted(root.rglob("*")):
        if p.is_file():
            entries.append({"path": str(p.relative_to(root)), "sha256": sha256_file(p), "bytes": p.stat().st_size})
    out.write_text(json.dumps({"version": 1, "files": entries}, indent=2))

def tarzst(root: pathlib.Path, dest: pathlib.Path) -> None:
    # tar first, then zstd via piped subprocess for portability
    with tempfile.NamedTemporaryFile(suffix=".tar", delete=False) as tf:
        tar_path = pathlib.Path(tf.name)
    with tarfile.open(tar_path, "w") as t:
        t.add(root, arcname=root.name)
    subprocess.check_call(["zstd", "-19", "-T0", "-o", str(dest), str(tar_path)])
    tar_path.unlink()

def cosign_sign(blob: pathlib.Path, key: str) -> pathlib.Path:
    sig = blob.with_suffix(blob.suffix + ".sig")
    subprocess.check_call(["cosign", "sign-blob", "--yes", "--key", key,
                           "--output-signature", str(sig), str(blob)])
    return sig

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--flavor", required=True, choices=["slim","standard","heavy","xl"])
    ap.add_argument("--app-dir", default="web/dist")
    ap.add_argument("--models-dir", default="bundle/models")
    ap.add_argument("--out-dir", default="release")
    ap.add_argument("--app-version", required=True)
    ap.add_argument("--set-id", required=True)
    ap.add_argument("--cosign-key", required=True)
    args = ap.parse_args()

    out = pathlib.Path(args.out_dir); out.mkdir(parents=True, exist_ok=True)

    # App bundle
    app_root = pathlib.Path(args.app_dir)
    write_manifest(app_root, out / "manifest.app.json")
    app_tar = out / f"sentinel-wasm-app-{args.app_version}.tar.zst"
    tarzst(app_root, app_tar)
    cosign_sign(out / "manifest.app.json", args.cosign_key)

    # Models bundle
    models_root = pathlib.Path(args.models_dir)
    write_manifest(models_root, out / "manifest.models.json")
    models_tar = out / f"sentinel-wasm-models-{args.set_id}.tar.zst"
    tarzst(models_root, models_tar)
    cosign_sign(out / "manifest.models.json", args.cosign_key)

    print(f"app: {app_tar}")
    print(f"models: {models_tar}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
```

### 4.4 `scripts/mirror_seed.py` (run on the connected seeder host only)

Same shape as `fetch_models.py`, but sources from `source.upstream` + `upstream_rev` in the lockfile and uploads into the mirror path layout. Skipped in prod builds; used only when rotating model pins.

### 4.5 `scripts/airgap_verify.py` (runs on the airgap host)

Single-binary-friendly verifier (PyInstaller-able if desired) that:

1. Verifies `manifest.app.sig` and `manifest.models.sig` against `cosign.pub`.
2. Checks every file's SHA256 against both manifests.
3. Prints a green banner or red error; exit code mirrors status.

Also provided as a WASM-in-a-page (`verifier.html`) for sites with a hard "no executables from USB" policy.

---

## 5. Pixi tasks — end-to-end

### 5.1 `pixi.toml` additions

```toml
[feature.wasm-build.dependencies]
# Runtimes for the build host. All pixi/conda-forge native.
nodejs        = "20.*"
python        = "3.12.*"
httpx         = "*"
tqdm          = "*"
zstd          = "*"
# Optional: CPU-side ONNX path for offline test runs of transformers.js models
onnxruntime   = "*"
# cosign is not on conda-forge; install via go or distro pkg on the build host;
# scripts shell out to the `cosign` binary.

[feature.wasm-build.tasks]
# Node/JS side
web-install        = "cd web && npm ci"
web-lint           = "cd web && npm run lint"
web-test           = "cd web && npm run test"
web-build          = { cmd = "cd web && npm run build", depends-on = ["web-install"] }

# Model side
mirror-seed        = "python scripts/mirror_seed.py --lockfile models.lock.json"
web-models-fetch   = "python scripts/fetch_models.py --manifest models.lock.json --out bundle/models"
web-models-verify  = "python scripts/verify_models.py --manifest models.lock.json --root bundle/models"

# Bundling
web-bundle-app     = { cmd = "python scripts/bundle_wasm.py --only app   --app-dir web/dist --flavor ${SENTINEL_FLAVOR:-standard} --app-version ${SENTINEL_APP_VERSION} --set-id ${SENTINEL_SET_ID} --cosign-key ${COSIGN_KEY_REF}", depends-on = ["web-build"] }
web-bundle-models  = { cmd = "python scripts/bundle_wasm.py --only models --models-dir bundle/models --flavor ${SENTINEL_FLAVOR:-standard} --app-version ${SENTINEL_APP_VERSION} --set-id ${SENTINEL_SET_ID} --cosign-key ${COSIGN_KEY_REF}", depends-on = ["web-models-verify"] }
web-bundle-all     = { depends-on = ["web-bundle-app", "web-bundle-models"] }

# Airgap verification (run inside CI in a network-isolated container)
airgap-verify      = "python scripts/airgap_verify.py --app-bundle release/sentinel-wasm-app-*.tar.zst --models-bundle release/sentinel-wasm-models-*.tar.zst --cosign-pub cosign.pub"

[environments]
wasm-build = ["wasm-build"]
```

### 5.2 Dev-host flow (connected)

```
pixi run -e wasm-build web-install
pixi run -e wasm-build web-build
pixi run -e wasm-build web-models-fetch
pixi run -e wasm-build web-models-verify
SENTINEL_APP_VERSION=0.7.2 SENTINEL_SET_ID=std-2026-04-19-1 \
COSIGN_KEY_REF=cosign://kms-prod \
pixi run -e wasm-build web-bundle-all
```

Output: two `.tar.zst` files + two `.sig` files + `cosign.pub` in `release/`.

### 5.3 Airgap host flow

1. Plug USB.
2. Copy the four files + `cosign.pub` to local disk.
3. Run `./sentinel-airgap-verify` (or open `verifier.html` in a browser, which uses a cosign-WASM build to do the same check in-page).
4. Extract both bundles into `~/sentinel/`.
5. Serve: `python -m http.server 8787 --directory ~/sentinel/app` (or any static server).
6. Browse to `http://localhost:8787/`. App boots, reads `../models/models.lock.json`, lights up roles, done.

The airgap host never runs pixi or npm. Installation is static-file copy + one static server.

### 5.4 CI

- `wasm-build.yml` — runs the dev-host flow above on `ubuntu-latest` with the mirror reachable; emits artifacts.
- `wasm-airgap-verify.yml` — spins a container with `network: none`, mounts the release artifacts, runs `airgap-verify` + Playwright smoke tests against the static server; asserts:
  - no outbound fetches during boot or during a scripted QA round-trip;
  - CSP headers match the airgap template;
  - service worker reports cache-only mode;
  - `registry verify --airgap` passes.
- `wasm-eval-local.yml` — nightly Inspect-AI eval suite against each local model tier; score deltas gate model-pin PRs.

---

## 6. Directory conventions on the airgap host

Recommended single-user layout:

```
~/sentinel/
├── app/                              # from sentinel-wasm-app-<ver>.tar.zst
│   ├── index.html
│   ├── assets/
│   └── sw.js
├── models/                           # from sentinel-wasm-models-<set>.tar.zst
│   ├── models.lock.json
│   ├── LICENSES/
│   └── <model-dirs>/
├── data/                             # user-generated (OPFS is browser-managed;
│                                     # this is for drag-drop inputs)
│   ├── ingest/                       # dropped GitHub bundles, Slack exports, etc.
│   └── exports/                      # snapshots exported by the app
├── logs/                             # optional: OTel exports
└── cosign.pub
```

The app expects `./models/` to sit as a sibling of `./app/` by default, reconfigurable in settings. The service worker precaches `/models/<id>/…` paths into its Cache Storage; after first boot, weights move from the on-disk `models/` into the browser's cache and can be removed if disk pressure requires (the app refuses to evict the on-disk copy if Cache Storage is the only replica — configurable).

---

## 7. Integration with the main spec (§30 versioning)

`docs/adrs/models/pins.yml` already carries provider/snapshot pins. Extend it to accept local-bundle pins, gated by the deployment mode:

```yaml
analyst:
  current:  { local: { bundle_sha256: "…", set_id: "std-2026-04-19-1", model_id: "Phi-3-medium-4k-instruct-q4f16" } }
  previous: { local: { bundle_sha256: "…", set_id: "std-2026-02-01-1", model_id: "Qwen2.5-7B-Instruct-q4f16" } }
  rollback: immediate

architect:
  current:  { local: { bundle_sha256: "…", set_id: "std-2026-04-19-1", model_id: "Qwen2.5-14B-Instruct-q4f16" } }
  previous: { local: { bundle_sha256: "…", set_id: "std-2026-02-01-1", model_id: "Qwen2.5-14B-Instruct-q4f16" } }
  rollback: 24h

developer:
  current:  { local: { bundle_sha256: "…", set_id: "std-2026-04-19-1", model_id: "Qwen2.5-Coder-7B-Instruct-q4f16" } }
  previous: { local: { bundle_sha256: "…", set_id: "std-2026-02-01-1", model_id: "Qwen2.5-Coder-7B-Instruct-q4f16" } }
  rollback: 24h
```

The gateway stamps `set_id` + `bundle_sha256` on every Langfuse-equivalent trace; `pixi run replay <work_order_id>` resolves the same set on a fresh airgap host if the bundle is still present, or fails explicitly if it isn't. Adding this pin shape to the schema is a one-line Pydantic extension in `sentinel.contracts.llm_route`.

---

## 8. License + supply chain

- Every weight file carries an SPDX identifier in `models.lock.json`; build refuses to assemble a bundle without one.
- Full license texts land in `models/LICENSES/`; `NOTICE` concatenates attributions.
- CycloneDX SBOM generated for:
  - the app bundle (npm tree + pixi tree, via `cyclonedx-npm` + `cyclonedx-py`);
  - the models bundle (one component per model, with SHA256, license, upstream URL, upstream revision).
- Both SBOMs attached to the GitHub Release alongside the cosign signatures.

---

## 9. Operating notes

- **Refresh rhythm.** App bundle: every release (~weeks). Models bundle: quarterly unless a model issue forces an earlier pin. Decouple the two so UX iterations don't pay the weight-refresh tax.
- **Storage management.** `slim` fits comfortably on a 16 GB stick; `heavy` needs a 32 GB stick; `xl` needs 64 GB or an external SSD. Document this in `INSTALL.md`.
- **Upgrade safety.** Keep the last validated models bundle on disk for 30 days. If the new bundle misbehaves, the verifier can point the app at the previous `models/` directory. The `compat_range` field protects you from mixing incompatible pairs.
- **Egress audit.** `wasm-airgap-verify.yml` is the gatekeeper; it runs the Playwright suite with OS-level egress forbidden and fails on any surprise `fetch`. If a PR introduces a new CDN dependency, this job breaks — intentionally.
- **Chain of custody.** USB transfers need a two-person rule in most regulated environments: one person signs (cosign at build host), another verifies (`airgap-verify` on destination). Both signatures captured in the install log.
- **Replay tooling.** `pixi run replay <work_order_id>` on an airgap host reads the trace, resolves persona/skill by git SHA (already in-repo), resolves model by `{set_id, bundle_sha256, model_id}` against the on-disk models directory. Deterministic re-execution is preserved.

---

## 10. Deltas to the main spec

Mechanical edits to `Sentinel-Build-Spec-vlatest.md`:

1. **§4 ADRs:** add **ADR-039 "Split airgap bundle + models.lock.json."** References this addendum.
2. **§4 ADRs:** amend **ADR-038** to note that the models bundle is a sibling artifact, not part of the app bundle.
3. **§16 `pixi.toml`:** add the `wasm-build` feature + its tasks (§5.1).
4. **§29 Registry CLI:** `registry verify --airgap` additionally verifies the pairing rule (§1.3) and the presence of `models.lock.json`.
5. **§30 Prompt & model versioning:** extend `pins.yml` schema to include the local-bundle shape (§7).
6. **§32 Threat model:** add "weight provenance" row — cosign-verified manifest, internal mirror is the only network dependency on the build host, SBOM per model.
7. **§34 CI/CD:** add `wasm-airgap-verify.yml` with `network: none`.
8. **§C Pins:** add a "local-bundle" column enumerating bundled model IDs + their `bundle_sha256` entries.
9. **§E Changelog:** append "added split-bundle airgap install (ADR-039); amended ADR-038."

---

## 11. What this does not solve

Keep expectations honest:

- **You still sneakernet weights.** This addendum does not conjure a pip install for a 14B model; it just makes the fetch a one-URL, checksum-pinned step.
- **Mirror is still infra.** "Zero infra" in your airgap zone; "one mirror server" on the connected side.
- **Model quality is still local-model quality.** All the limits in the all-local addendum §12 apply unchanged.
- **No model-marketplace UX.** Users don't "download a new model from inside the app." They wait for the next signed models bundle.

These are features of the install model, not defects. If any of them is a blocker, you want the hybrid or gateway flavor, not this one.

---

## 12. Recommendation

Adopt the split-bundle architecture as the default release format for the all-local flavor. It:

- keeps pixi as the build driver;
- reduces the ongoing sneakernet cost by ~280× on typical UI-only releases (50 MB vs. 14 GB);
- makes weight provenance and license review explicit and auditable;
- aligns replay semantics with the server build via a shared `pins.yml` shape;
- adds exactly one new piece of infra (the internal mirror), and only on the connected side.

This is the cheapest possible way to reconcile "pixi-driven build + airgap install" with "no pip package for 7B+ models." Nothing about it is speculative — every piece (web-llm MLC bundles, transformers.js, cosign, CycloneDX, conda-forge Node/Python/zstd) is shipping today.
