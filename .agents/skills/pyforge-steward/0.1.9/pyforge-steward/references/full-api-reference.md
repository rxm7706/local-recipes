## Full API Reference

Every export the Forge extraction found in the brief's scope, by module, in source
order: signature, one line, citation. This lists what the code defines; other
components still act through the CLI (see Usage).

### `src/pyforge/steward/cli.py`

- `def retrofit_help(path: tuple[str, ...], text: str) -> str` — `text` marked disabled for each OFF switch that gates the duty or sub-verb at `path`. [AST:src/pyforge/steward/cli.py:L301]
- `def retrofit_verb_path(ns: argparse.Namespace) -> tuple[str, ...]` — the invoked path: the duty plus its `<duty>_verb` sub-verb when the parser set one. [AST:src/pyforge/steward/cli.py:L314]
- `def require_retrofit_flags(ns: argparse.Namespace) -> None` — raises `FlagOff` naming the first OFF switch that gates the invoked duty; returns when every one reads ON. [AST:src/pyforge/steward/cli.py:L323]
- `def build_parser() -> argparse.ArgumentParser` — the `prog="steward"` parser, one subparser per name in `DUTIES`. [AST:src/pyforge/steward/cli.py:L349]
- `def resolve_duty(name: str) -> Duty` — the duty implementation for `name`. [AST:src/pyforge/steward/cli.py:L1922]
- `def main(argv: Sequence[str] | None = None) -> int` — parses, checks the invoked duty's kill switches, runs `resolve_duty(ns.duty).run(ns)` and returns the exit code; a `SystemExit` with an integer outside the documented codes returns 70. [AST:src/pyforge/steward/cli.py:L2064]

### `src/pyforge/steward/interfaces.py`

- `class DutyResult` — what a duty returns, frozen: `ok: bool`, `summary: str`, `details: dict[str, object]`. [AST:src/pyforge/steward/interfaces.py:L20]
- `class Duty(Protocol)` — structural contract every duty satisfies: `name: str` and `run(ns: argparse.Namespace) -> DutyResult`. [AST:src/pyforge/steward/interfaces.py:L29]
- `class NullDuty` — the null engine: satisfies `Duty` and does nothing; built with `name: str`. [AST:src/pyforge/steward/interfaces.py:L39]

### `src/pyforge/steward/ci.py`

- `class CiDeps` — dataclass of the duty's seams: `root: Path`, `runner: SubprocessRunner`, `repo: str`, `flag_on`, `now`, `registry_path: Path | None`. [AST:src/pyforge/steward/ci.py:L57]
- `def run_status(deps: CiDeps, *, json_out: bool) -> DutyResult` — the `ci status` verb. [AST:src/pyforge/steward/ci.py:L918]
- `def run_vars(deps: CiDeps, *, refresh: bool) -> DutyResult` — the `ci vars` verb. [AST:src/pyforge/steward/ci.py:L991]
- `def run_pause(deps: CiDeps, *, target: str, reason: str, review_by: str, yes: bool, remove_merge_gate: bool) -> DutyResult` — the `ci pause` verb. [AST:src/pyforge/steward/ci.py:L1164]
- `def run_resume(deps: CiDeps, *, target: str, yes: bool) -> DutyResult` — the `ci resume` verb. [AST:src/pyforge/steward/ci.py:L1278]
- `class CiDuty` — `name = "ci"`; `run(ns)` dispatches on `ns.ci_verb` to the four functions above. [AST:src/pyforge/steward/ci.py:L1367]

### `src/pyforge/steward/cutover.py`

- `def plan(ns: argparse.Namespace, root: Path) -> DutyResult` — `steward cutover plan`: `--check` (the default) judges the ledger and writes nothing; `--regenerate` and `--append` write it unless the kill switch reads off. [AST:src/pyforge/steward/cutover.py:L110]
- `def running_loop_states(home: Path | None = None, repo_root: Path | None = None) -> list[Path]` — every state file that does not show its loop over, sorted: read under the loop home (`home`, else `BMAD_LOOP_HOME_ROOT`, else `~/.bmad-loops`) and, when `repo_root` is given, under that checkout's `.bmad-loop/runs/`. [AST:src/pyforge/steward/cutover.py:L179]
- `def loops_running(home: Path | None = None) -> bool` — whether any loop under the loop home is not shown over (`running_loop_states`). [AST:src/pyforge/steward/cutover.py:L200]
- `def flip_root(flags_path: Path, target: str, realization: Path, *, loop_home: Path | None = None, repo_root: Path | None = None) -> None` — sets the root-of-record flag's `defaultVariant` to `target`; raises `CutoverRootError` on an unknown variant or while a loop runs, naming the running state file. [AST:src/pyforge/steward/cutover.py:L205]
- `class CutoverDuty` — `name = "cutover"`; `run(ns)` sends `plan` to `plan` and `flip` to `flip_root`. [AST:src/pyforge/steward/cutover.py:L265]

### `src/pyforge/steward/estate.py`

- `class EstateDeps` — injectable seams for unit tests: `root`, `runner`, `branch`, `dirty`, `head_sha`, `platform`, `flag_on`, `bmad_latest`, `now`, `enforce_require: bool`. [AST:src/pyforge/steward/estate.py:L46]
- `def run_plan(deps: EstateDeps, *, json_out: bool, due_only: bool) -> DutyResult` — the `estate plan` verb. [AST:src/pyforge/steward/estate.py:L439]
- `def run_refresh(deps: EstateDeps, *, transitive: bool) -> DutyResult` — the `estate refresh` verb. [AST:src/pyforge/steward/estate.py:L603]
- `def run_status(deps: EstateDeps, *, json_out: bool, show_all: bool) -> DutyResult` — the `estate status` verb. [AST:src/pyforge/steward/estate.py:L720]
- `class EstateDuty` — `name = "estate"`; `run(ns)` dispatches on `ns.estate_verb`. [AST:src/pyforge/steward/estate.py:L748]

### `src/pyforge/steward/pages_duty.py`

- `class PagesDeps` — everything a verb reaches outside itself: `root`, `runner`, `flag_on`, `registry_verdict`, `write_fleet_status`, `now`, `sleep`. [AST:src/pyforge/steward/pages_duty.py:L112]
- `def head_commit_time(root: Path) -> str | None` — `git log -1 --format=%cI HEAD` at `root`, or `None` when `root` is not a git checkout. [AST:src/pyforge/steward/pages_duty.py:L126]
- `def write_fleet_status(root: Path) -> Path` — writes the fleet board's input from the tracked ledgers, stamped with HEAD's commit time. [AST:src/pyforge/steward/pages_duty.py:L144]
- `def ci_registry_verdict(root: Path, runner: SubprocessRunner) -> tuple[str | None, str]` — the `pages` row's verdict through `ci status`'s reader, or why it is unavailable. [AST:src/pyforge/steward/pages_duty.py:L160]
- `def run_build(deps: PagesDeps, *, json_out: bool = False, dry_run: bool = False, stamp: bool = False, site_url: str | None = None) -> DutyResult` — the `pages build` verb. [AST:src/pyforge/steward/pages_duty.py:L248]
- `def run_deploy(deps: PagesDeps, *, dry_run: bool = False, wait: bool = False) -> DutyResult` — the `pages deploy` verb. [AST:src/pyforge/steward/pages_duty.py:L342]
- `def run_status(deps: PagesDeps, *, json_out: bool = False, site_url: str | None = None) -> DutyResult` — the `pages status` verb. [AST:src/pyforge/steward/pages_duty.py:L501]
- `class PagesDuty` — `name = "pages"`; `run(ns)` dispatches on `ns.pages_verb`. [AST:src/pyforge/steward/pages_duty.py:L526]

### `src/pyforge/steward/preflight_verify.py`

- `class Owed` — one run or push whose lanes were never run locally: `when`, `where`, `head`, `lanes`, `why` (each `str`) and `line() -> str`. [AST:src/pyforge/steward/preflight_verify.py:L52]
- `class VerifyDeps` — what the duty reads and runs: `root: Path`, `runner`, `out`, `err`, `environ`, `head`. [AST:src/pyforge/steward/preflight_verify.py:L70]
- `def deferred_runs(path: Path, since: date | None) -> tuple[list[Owed], list[str]]` — every journaled run record on or after `since` (UTC) whose `deferred` list is not empty. [AST:src/pyforge/steward/preflight_verify.py:L91]
- `def skipped_pushes(path: Path, since: date | None) -> tuple[list[Owed], list[str]]` — every skip-log line on or after `since` (UTC), branch deletes left out. [AST:src/pyforge/steward/preflight_verify.py:L141]
- `def full_preflight_env(base: Mapping[str, str]) -> dict[str, str]` — the hook's environment for the preflight, with the scope forced to `full`. [AST:src/pyforge/steward/preflight_verify.py:L169]
- `def verify_deferred(deps: VerifyDeps, *, since: date | None) -> DutyResult` — lists what was left to CI since `since`, then runs the full preflight on HEAD. [AST:src/pyforge/steward/preflight_verify.py:L192]
- `class PreflightDuty` — `steward preflight`: one verb, `verify-deferred`. [AST:src/pyforge/steward/preflight_verify.py:L249]

### `src/pyforge/steward/bootstrap.py`

- `class PrereqResult` — one prerequisite row, frozen: `name`, `ok`, `found`, `required`, `remedy` and `to_dict()`; carries a remedy name whenever `ok` is false. [AST:src/pyforge/steward/bootstrap.py:L73]
- `def repo_root() -> Path` — walks up from this module to the local-recipes checkout root; raises `RuntimeError` outside one. [AST:src/pyforge/steward/bootstrap.py:L92]
- `def pixi_floor_version(*, root: Path | None = None) -> str` — the pixi floor from `pixi.toml`'s `requires-pixi`, the registry's own source. [AST:src/pyforge/steward/bootstrap.py:L105]
- `def check_prereq(name: str, *, pixi_floor: str, remedies: dict[str, dict[str, str]] | None = None) -> PrereqResult` — checks one prerequisite and attaches a named remedy on failure (from `remedies`, else the code table). [AST:src/pyforge/steward/bootstrap.py:L157]
- `def prereq_names(root: Path) -> tuple[str, ...]` — the tools `gather_prereqs` checks: the data file's default-profile software rows, else the code's own order (pixi, git, gh). [AST:src/pyforge/steward/bootstrap.py:L210]
- `def prereq_remedies(root: Path) -> dict[str, dict[str, str]]` — each prerequisite's named remedies from its desktop row, else the code table. [AST:src/pyforge/steward/bootstrap.py:L230]
- `def gather_prereqs(*, root: Path | None = None) -> tuple[PrereqResult, ...]` — one `check_prereq` result per default-profile software tool, against the pixi floor. [AST:src/pyforge/steward/bootstrap.py:L237]
- `def shell_init_script(*, root: Path | None = None) -> str` — the idempotent shell snippet: `PYFORGE_REPO_ROOT`, `~/.pixi/bin` on `PATH`, and a bash completion over the parser's duty names. [AST:src/pyforge/steward/bootstrap.py:L245]
- `def shell_init_payload(*, root: Path | None = None) -> dict[str, object]` — the `--json` form: `path_prepend`, `env`, `completions`, `script`. [AST:src/pyforge/steward/bootstrap.py:L270]
- `def format_shell_init(*, as_json: bool, root: Path | None = None) -> str` — the payload as JSON, or the script. [AST:src/pyforge/steward/bootstrap.py:L285]
- `class InitDuty` — `name = "init"`; `run(ns)` returns `machine.run_init(ns)`. [AST:src/pyforge/steward/bootstrap.py:L291]
- `class ShellInitDuty` — `name = "shell-init"`; `run(ns)` emits the snippet for `eval`. [AST:src/pyforge/steward/bootstrap.py:L302]
- `class SetupStep` — one idempotent bootstrap step, frozen: `name`, `ok`, `detail`, `remedy` and `to_dict()`. [AST:src/pyforge/steward/bootstrap.py:L319]
- `def setup_steps(*, dest: Path, url: str | None, env: str) -> tuple[SetupStep, ...]` — clone (when missing), pixi install, and hooks; idempotent. [AST:src/pyforge/steward/bootstrap.py:L366]
- `def format_setup_report(steps: tuple[SetupStep, ...], *, as_json: bool) -> str` — the `setup` report: text ending `steward setup: PASS` or `FAIL`, or JSON (`ok`, `steps`). [AST:src/pyforge/steward/bootstrap.py:L457]
- `def scaffold_pyforge_toml(*, root: Path) -> bool` — writes a minimal `pyforge.toml` when absent; true when it created one. [AST:src/pyforge/steward/bootstrap.py:L471]
- `class ValidateFastStep` — one gate step: `name`, `ok`, `detail`, `remedy` and `to_dict()`. [AST:src/pyforge/steward/bootstrap.py:L484]
- `def validate_fast_steps(*, root: Path, env: str) -> tuple[ValidateFastStep, ...]` — the fast gate, stopping at the first failure: prerequisites, `environment.yaml` sync (skipped when the file is absent), `steward --version` in `env`. [AST:src/pyforge/steward/bootstrap.py:L499]
- `def format_validate_fast_report(steps: tuple[ValidateFastStep, ...], *, as_json: bool) -> str` — the gate report: text ending `steward validate-fast: PASS` or `FAIL`, or JSON (`ok`, `steps`). [AST:src/pyforge/steward/bootstrap.py:L572]
- `def initrepo_steps(*, root: Path, env: str) -> tuple[SetupStep | ValidateFastStep, ...]` — onboards a checkout: the pixi project check, the `pyforge.toml` scaffold, `pixi install -e <env>`, then the `validate-fast` steps. [AST:src/pyforge/steward/bootstrap.py:L586]
- `def format_initrepo_report(steps: tuple[SetupStep | ValidateFastStep, ...], *, as_json: bool) -> str` — the onboard report: text ending `steward initrepo: PASS` or `FAIL`, or JSON (`ok`, `steps`). [AST:src/pyforge/steward/bootstrap.py:L626]
- `class SetupDuty` — `name = "setup"`; `run(ns)` runs `setup_steps` for `--dest`, `--url` and `--env`. [AST:src/pyforge/steward/bootstrap.py:L647]
- `class InitRepoDuty` — `name = "initrepo"`; `run(ns)` runs `initrepo_steps` for `--repo` and `--env`. [AST:src/pyforge/steward/bootstrap.py:L665]
- `class ValidateFastDuty` — `name = "validate-fast"`; `run(ns)` runs `validate_fast_steps` for `--repo` and `--env`. [AST:src/pyforge/steward/bootstrap.py:L682]

### `src/pyforge/steward/machine.py`

- `class DataFileError(PyforgeError, Exception)` — the data file is absent, unreadable or breaks its schema; the verb cannot judge. [AST:src/pyforge/steward/machine.py:L121]
- `def host_platform(system: str | None = None, machine: str | None = None) -> str` — this machine as a pixi platform name (`osx-arm64`, `linux-64`, `win-64`, …). [AST:src/pyforge/steward/machine.py:L143]
- `def read_mounts() -> str | None` — the mount table as `/proc/self/mounts` prints it, or `None` where there is none. [AST:src/pyforge/steward/machine.py:L169]
- `def temporary_directory(environ: Mapping[str, str]) -> str` — the directory `tempfile` would use for `environ`: the first of `TMPDIR`, `TEMP` and `TMP` that is set, else `/tmp`. [AST:src/pyforge/steward/machine.py:L177]
- `def mount_of(path: str, mounts: str) -> tuple[str, str] | None` — `(mount point, filesystem type)` of the mount that holds `path` (resolved), from a `/proc/self/mounts` text: the longest mount point that is `path` or one of its parents; `None` when no line parses. [AST:src/pyforge/steward/machine.py:L183]
- `def on_memory_filesystem(path: str, mounts: str | None) -> bool` — is `path` on tmpfs or ramfs? `False` when the mount table is absent or names no mount for it. [AST:src/pyforge/steward/machine.py:L199]
- `class MachineDeps` — everything a probe reaches outside the module, each field replaced in unit tests: `root`, `runner`, `which`, `platform`, `environ`, `home`, `session_findings`, `register_row`, `register_probe`, `env_sync`, `lane_environments`, `pixi_floor`. [AST:src/pyforge/steward/machine.py:L262]
- `def production_deps(root: Path) -> MachineDeps` — `MachineDeps(root=root)`, every other seam at its default. [AST:src/pyforge/steward/machine.py:L280]
- `def validate_data(doc: object) -> list[str]` — every way `doc` breaks the data file's contract, as sentences; empty when it holds. [AST:src/pyforge/steward/machine.py:L403]
- `def load_data(root: Path) -> dict[str, Any]` — the data file under `root`, validated; raises `DataFileError` when it is absent, unreadable or invalid. [AST:src/pyforge/steward/machine.py:L513]
- `def profile_closure(data: Mapping[str, Any], chosen: Sequence[str]) -> list[str]` — `chosen` and every profile they require, each once, a required profile before the one that requires it. [AST:src/pyforge/steward/machine.py:L532]
- `def desktop_software_rows(root: Path) -> tuple[tuple[str, dict[str, Any]], ...]` — each tool the default profile's software rows name, in file order, with its row's remedy. [AST:src/pyforge/steward/machine.py:L556]
- `def desktop_software_tools(root: Path) -> tuple[str, ...]` — those tools' names, in file order: what `gather_prereqs` checks. [AST:src/pyforge/steward/machine.py:L568]
- `class Outcome` — what one probe found: `status`, `detail`, `found`, `required`, `composes`, `tool`, `missing`. [AST:src/pyforge/steward/machine.py:L577]
- `class CheckResult` — one row's result: `row`, `status`, `detail`, `found`, `required`, `composes`, `missing`, with the properties `id` and `advisory`. [AST:src/pyforge/steward/machine.py:L590]
- `def select_rows(data: Mapping[str, Any], profiles: Sequence[str], classes: Sequence[str] | None) -> list[dict[str, Any]]` — the rows of `profiles` in file order, narrowed to `classes`, plus every row one of them needs. [AST:src/pyforge/steward/machine.py:L1107]
- `class ProfileVerdict` — one profile's verdict: `id`, `title`, `chosen`, `supported`, `ready`, `requires`, `reason`, `counts`, `classes`; `narrowed` is true under `--class`. [AST:src/pyforge/steward/machine.py:L1124]
- `class Report` — `platform`, `root`, `profiles`, `checks`, `found`; `ok` is true when every chosen profile is ready. [AST:src/pyforge/steward/machine.py:L1142]
- `def run_checks(data: dict[str, Any], deps: MachineDeps, *, chosen: Sequence[str], classes: Sequence[str] | None = None, deep: bool = False) -> Report` — runs the rows of `chosen` and of the profiles they require, and judges each profile. [AST:src/pyforge/steward/machine.py:L1164]
- `def remedy_commands(row: Mapping[str, Any], missing: Sequence[str], found: Mapping[str, str]) -> list[str]` — the row's remedy as exact commands: `{env}` once per missing environment, `{found:<id>}` filled in. [AST:src/pyforge/steward/machine.py:L1218]
- `def legacy_prereqs(report: Report) -> list[dict[str, object]]` — the `prereqs` array `init --json` carried before the profiles: the default profile's software tools. [AST:src/pyforge/steward/machine.py:L1265]
- `def report_payload(report: Report) -> dict[str, object]` — the `--json` document: `ok`, `platform`, `root`, `data`, `profiles`, `checks`, `prereqs`. [AST:src/pyforge/steward/machine.py:L1288]
- `def format_report(report: Report) -> str` — the text report: each profile's checks, each failed or blocked one with its `remedy (who): command` lines, then one `steward init: <profile> READY` or `NOT READY` line per chosen profile. [AST:src/pyforge/steward/machine.py:L1313]
- `def listing_payload(data: Mapping[str, Any], profiles: Sequence[str]) -> dict[str, object]` — the `--list --json` document: `data`, `profiles`, `checks`. [AST:src/pyforge/steward/machine.py:L1347]
- `def format_listing(data: Mapping[str, Any], profiles: Sequence[str]) -> str` — the `--list` text: each profile with its checks and their remedies; nothing is probed. [AST:src/pyforge/steward/machine.py:L1379]
- `def run_init(ns: argparse.Namespace, *, deps: MachineDeps | None = None) -> DutyResult` — `steward init`: loads the data file, runs the chosen profiles' rows and reports; asks for exit 3 when the data file cannot be loaded and 2 for an unknown profile; never exits. [AST:src/pyforge/steward/machine.py:L1400]
