"""Acceptance tests for scripts/protected_refs_ruleset_check.py (Story 85.2 / CAP-165)."""
from __future__ import annotations

import importlib.util
import json
import subprocess
import sys
from pathlib import Path
from unittest import mock

from pyforge.core import planning_store

REPO_ROOT = Path(__file__).resolve().parents[2]
DETECTOR_PATH = REPO_ROOT / "scripts" / "protected_refs_ruleset_check.py"
LIB_PATH = REPO_ROOT / "scripts" / "_protected_refs_ruleset_lib.py"
DOCUMENT_PATH = REPO_ROOT / "docs" / "governance" / "rulesets" / "protected-refs.json"


def _load_module(path: Path, name: str):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def _load_detector():
    return _load_module(DETECTOR_PATH, "protected_refs_ruleset_check_under_test")


def _load_lib():
    return _load_module(LIB_PATH, "protected_refs_ruleset_lib_under_test")


def _matching_live_fixture() -> dict:
    lib = _load_lib()
    return lib.render_document(lib.load_roster())


def test_document_renders_byte_identical_to_tracked() -> None:
    lib = _load_lib()
    rendered = lib.serialize_document(lib.render_document())
    on_disk = DOCUMENT_PATH.read_text(encoding="utf-8")
    assert on_disk == rendered


def test_fixture_match_exits_zero(tmp_path: Path) -> None:
    fixture_path = tmp_path / "live_match.json"
    fixture_path.write_text(json.dumps(_matching_live_fixture(), indent=2) + "\n", encoding="utf-8")
    proc = subprocess.run(
        [
            sys.executable,
            str(DETECTOR_PATH),
            "--fixture",
            str(fixture_path),
            "--skip-live",
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_missing_pattern_exits_one(tmp_path: Path) -> None:
    doc = _matching_live_fixture()
    rs = next(r for r in doc["rulesets"] if r["name"] == "protected-refs-loop-branches")
    rs["conditions"]["ref_name"]["include"] = [
        p for p in rs["conditions"]["ref_name"]["include"] if "loop" not in p
    ]
    fixture_path = tmp_path / "missing_loop_pattern.json"
    fixture_path.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    proc = subprocess.run(
        [
            sys.executable,
            str(DETECTOR_PATH),
            "--fixture",
            str(fixture_path),
            "--skip-live",
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 1
    assert "ref_name include" in proc.stdout or "rules" in proc.stdout


def test_missing_rule_exits_one(tmp_path: Path) -> None:
    doc = _matching_live_fixture()
    for rs in doc["rulesets"]:
        if rs["name"] == "protected-refs-loop-branches":
            rs["rules"] = [{"type": "deletion"}]
    fixture_path = tmp_path / "missing_non_ff_rule.json"
    fixture_path.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    proc = subprocess.run(
        [
            sys.executable,
            str(DETECTOR_PATH),
            "--fixture",
            str(fixture_path),
            "--skip-live",
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 1
    assert "non_fast_forward" in proc.stdout


def test_bypass_actors_exits_one(tmp_path: Path) -> None:
    doc = _matching_live_fixture()
    for rs in doc["rulesets"]:
        if rs["target"] == "tag":
            rs["bypass_actors"] = [{"actor_id": 1, "actor_type": "RepositoryRole"}]
    fixture_path = tmp_path / "bypass_actors.json"
    fixture_path.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    proc = subprocess.run(
        [
            sys.executable,
            str(DETECTOR_PATH),
            "--fixture",
            str(fixture_path),
            "--skip-live",
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 1
    assert "bypass_actors" in proc.stdout


def test_hand_edited_document_fails(tmp_path: Path) -> None:
    lib = _load_lib()
    detector = _load_detector()
    bad_doc = tmp_path / "protected-refs.json"
    bad_doc.write_text("{}\n", encoding="utf-8")
    diffs = detector.check_document_freshness(
        lib.load_roster(), document_path=bad_doc
    )
    assert any("byte-identical" in d for d in diffs)


def test_unauthenticated_rate_limit_exits_two() -> None:
    detector = _load_detector()
    with mock.patch.object(
        detector,
        "gh_has_authenticated_quota",
        return_value=(False, "gh api rate_limit shows no authenticated quota (core limit 60)"),
    ):
        with mock.patch.object(sys, "argv", ["protected_refs_ruleset_check.py"]):
            code = detector.main()
    assert code == 2


def test_unauthenticated_preserves_local_findings() -> None:
    detector = _load_detector()
    lib = _load_lib()
    with mock.patch.object(
        detector,
        "check_document_freshness",
        return_value=["document drift example"],
    ):
        with mock.patch.object(
            detector,
            "gh_has_authenticated_quota",
            return_value=(False, "no authenticated quota"),
        ):
            diffs, override = detector.run_check(
                roster=lib.load_roster(),
                fixture_live=None,
                repo="rxm7706/local-recipes",
                skip_live=False,
            )
    assert override == 2
    assert "document drift example" in diffs
    assert any("no authenticated quota" in d for d in diffs)


def test_enforcement_drift_exits_one(tmp_path: Path) -> None:
    doc = _matching_live_fixture()
    for rs in doc["rulesets"]:
        rs["enforcement"] = "disabled"
    fixture_path = tmp_path / "enforcement_disabled.json"
    fixture_path.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    proc = subprocess.run(
        [
            sys.executable,
            str(DETECTOR_PATH),
            "--fixture",
            str(fixture_path),
            "--skip-live",
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 1
    assert "enforcement" in proc.stdout


def test_exclude_drift_exits_one(tmp_path: Path) -> None:
    doc = _matching_live_fixture()
    for rs in doc["rulesets"]:
        if rs["name"] == "protected-refs-loop-branches":
            rs["conditions"]["ref_name"]["exclude"] = ["refs/heads/loop/skip/**"]
    fixture_path = tmp_path / "exclude_drift.json"
    fixture_path.write_text(json.dumps(doc, indent=2) + "\n", encoding="utf-8")
    proc = subprocess.run(
        [
            sys.executable,
            str(DETECTOR_PATH),
            "--fixture",
            str(fixture_path),
            "--skip-live",
        ],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 1
    assert "ref_name exclude" in proc.stdout


def test_api_error_exits_two() -> None:
    detector = _load_detector()
    with mock.patch.object(detector, "gh_has_authenticated_quota", return_value=(True, "")):
        with mock.patch.object(
            detector,
            "fetch_live_rulesets",
            return_value=(None, "HTTP 403"),
        ):
            lib = _load_lib()
            diffs, override = detector.run_check(
                roster=lib.load_roster(),
                fixture_live=None,
                repo="rxm7706/local-recipes",
                skip_live=False,
            )
    assert override == 2


def test_the_protected_ref_list_is_declared_once_in_the_roster() -> None:
    """Story 85.2: the list lives in guild-roster.json only. A copy in marshal-policy.toml duplicated it and
    broke marshal's strict policy loader, which refuses unknown top-level keys. The policy file moved from
    ``projects/pyforge-marshal/planning-artifacts`` into marshal's initiative folder of the v7 planning store, so the
    test asks ``planning_store`` for it."""
    import tomllib

    policy = planning_store.initiative_dir(REPO_ROOT, "marshal") / "marshal-policy.toml"
    assert "protected_refs" not in tomllib.loads(policy.read_text(encoding="utf-8"))


def test_the_missing_cutover_tag_is_absent_from_the_tag_ruleset() -> None:
    """2026-12-27: the tag `pre-bmad-v7` is absent, so the tracked tag ruleset names neither the ref nor a namespace
    of that name. Applying a live GitHub ruleset change stays the operator's act."""
    tracked = json.loads(DOCUMENT_PATH.read_text(encoding="utf-8"))
    tags = next(rs for rs in tracked["rulesets"] if rs["name"] == "protected-refs-tags")
    include = tags["conditions"]["ref_name"]["include"]
    assert "refs/tags/pre-bmad-v7" not in include
    assert "refs/tags/pre-bmad-v7/**" not in include


def test_an_entry_without_a_trailing_slash_renders_as_the_exact_ref() -> None:
    lib = _load_lib()
    roster = {
        "protected_refs": [
            {
                "refname": "refs/tags/archive/",
                "kind": "archive-tag",
                "scope": "both",
                "rules": ["deletion"],
            },
            {
                "refname": "refs/tags/pre-x",
                "kind": "cutover-tag",
                "scope": "both",
                "rules": ["deletion"],
            },
        ]
    }
    tags = next(rs for rs in lib.render_document(roster)["rulesets"] if rs["name"] == "protected-refs-tags")
    assert tags["conditions"]["ref_name"]["include"] == [
        "refs/tags/archive/**",
        "refs/tags/pre-x",
    ]


def test_mutation_missing_creation_rule_fails() -> None:
    lib = _load_lib()
    declared = lib.rulesets_by_name(lib.render_document())
    live = dict(declared)
    restrict = live.pop("protected-refs-restrict-preserve-branch-creation")
    restrict = dict(restrict)
    restrict["rules"] = []
    live["protected-refs-restrict-preserve-branch-creation"] = restrict
    diffs = lib.compare_ruleset_maps(declared, live)
    assert any("creation" in d for d in diffs)


def test_detector_declares_runtime_scope() -> None:
    detector = _load_detector()
    assert detector.DETECTOR == {"scope": "runtime"}


# --- Story 118.9 (STEWRD-CAP-178): gitops/** is written by the deploy key alone ---------


def _gitops(doc: dict) -> dict:
    return next(r for r in doc["rulesets"] if r["name"] == "protected-refs-gitops-branches")


def test_the_gitops_ruleset_is_the_only_one_with_a_bypass_actor() -> None:
    lib = _load_lib()
    doc = lib.render_document()
    gitops = _gitops(doc)
    assert gitops["conditions"]["ref_name"]["include"] == ["refs/heads/gitops/**"]
    assert [rule["type"] for rule in gitops["rules"]] == ["creation", "update", "deletion", "non_fast_forward"]
    assert gitops["bypass_actors"] == [{"actor_id": None, "actor_type": "DeployKey", "bypass_mode": "always"}]
    assert all(rs["bypass_actors"] == [] for rs in doc["rulesets"] if rs is not gitops)


def test_a_live_gitops_ruleset_without_its_deploy_key_bypass_drifts() -> None:
    lib = _load_lib()
    declared = lib.rulesets_by_name(lib.render_document())
    live_doc = lib.render_document()
    _gitops(live_doc)["bypass_actors"] = []
    diffs = lib.compare_ruleset_maps(declared, lib.rulesets_by_name(live_doc))
    assert diffs == [
        "protected-refs-gitops-branches: bypass_actors [] != declared "
        "[{'actor_id': None, 'actor_type': 'DeployKey', 'bypass_mode': 'always'}]"
    ]


def test_a_live_gitops_ruleset_with_another_bypass_actor_drifts() -> None:
    lib = _load_lib()
    declared = lib.rulesets_by_name(lib.render_document())
    live_doc = lib.render_document()
    _gitops(live_doc)["bypass_actors"].append({"actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "always"})
    diffs = lib.compare_ruleset_maps(declared, lib.rulesets_by_name(live_doc))
    assert len(diffs) == 1 and "protected-refs-gitops-branches: bypass_actors" in diffs[0]


def test_a_live_gitops_ruleset_missing_a_rule_drifts() -> None:
    lib = _load_lib()
    declared = lib.rulesets_by_name(lib.render_document())
    live_doc = lib.render_document()
    _gitops(live_doc)["rules"] = [{"type": "deletion"}, {"type": "non_fast_forward"}]
    diffs = lib.compare_ruleset_maps(declared, lib.rulesets_by_name(live_doc))
    assert any("missing rule 'creation'" in d for d in diffs)
    assert any("missing rule 'update'" in d for d in diffs)


def test_the_roster_may_name_only_a_deploy_key_bypass_on_a_branch() -> None:
    import pytest

    lib = _load_lib()
    roster = lib.load_roster()
    for bad in (
        {"refname": "refs/heads/x/", "kind": "operational-branch", "scope": "origin", "rules": ["deletion"], "bypass": ["RepositoryRole"]},
        {"refname": "refs/tags/x/", "kind": "legacy", "scope": "origin", "rules": ["deletion"], "bypass": ["DeployKey"]},
    ):
        with pytest.raises(ValueError):
            lib.render_document({**roster, "protected_refs": [*roster["protected_refs"], bad]})


def test_more_than_one_write_enabled_deploy_key_is_a_finding() -> None:
    lib = _load_lib()
    assert lib.deploy_key_findings([]) == []
    assert lib.deploy_key_findings([{"title": "GITOPS_DEPLOY_KEY", "read_only": False}, {"title": "ro", "read_only": True}]) == []
    (finding,) = lib.deploy_key_findings(
        [{"title": "GITOPS_DEPLOY_KEY", "read_only": False}, {"title": "other", "read_only": False}]
    )
    assert "2 write-enabled deploy keys (GITOPS_DEPLOY_KEY, other)" in finding


def test_the_live_check_reads_the_deploy_keys_and_fails_closed() -> None:
    detector = _load_detector()
    lib = _load_lib()
    roster = lib.load_roster()
    live = lib.rulesets_by_name(lib.render_document(roster))
    two_writers = [{"title": "a", "read_only": False}, {"title": "b", "read_only": False}]
    with mock.patch.object(detector, "gh_has_authenticated_quota", return_value=(True, "")), mock.patch.object(
        detector, "check_document_freshness", return_value=[]
    ), mock.patch.object(detector, "fetch_live_rulesets", return_value=(live, "")):
        with mock.patch.object(detector, "fetch_deploy_keys", return_value=(two_writers, "")):
            diffs, override = detector.run_check(roster=roster, fixture_live=None, repo="o/r", skip_live=False)
        assert override is None and len(diffs) == 1 and "write-enabled deploy keys" in diffs[0]
        with mock.patch.object(detector, "fetch_deploy_keys", return_value=(None, "HTTP 404")):
            diffs, override = detector.run_check(roster=roster, fixture_live=None, repo="o/r", skip_live=False)
        assert override == 2 and diffs == ["deploy key fetch failed: HTTP 404"]
        with mock.patch.object(detector, "_gh_json", return_value=({"not": "a list"}, "")):
            assert detector.fetch_deploy_keys("o/r") == (None, "deploy keys response was not an array")
        with mock.patch.object(detector, "_gh_json", return_value=([{"title": "k", "read_only": True}, "x"], "")):
            assert detector.fetch_deploy_keys("o/r") == ([{"title": "k", "read_only": True}], "")


def test_a_deploy_key_bypass_on_any_ref_but_the_gitops_entry_is_a_finding() -> None:
    import pytest

    lib = _load_lib()
    detector = _load_detector()
    roster = lib.load_roster()
    for refname in ("refs/heads/loop/", "refs/heads/attempt-preserve/", "refs/heads/gitops-other/"):
        entries = [
            {**entry, "bypass": ["DeployKey"]} if entry["refname"] == refname else entry
            for entry in roster["protected_refs"]
        ]
        if refname not in {entry["refname"] for entry in entries}:
            entries.append(
                {"refname": refname, "kind": "operational-branch", "scope": "origin", "bypass": ["DeployKey"]}
            )
        bad = {**roster, "protected_refs": entries}
        with pytest.raises(ValueError, match="only 'refs/heads/gitops/' may declare a bypass actor"):
            lib.render_document(bad)
        diffs, override = detector.run_check(roster=bad, fixture_live=None, repo="o/r", skip_live=True)
        assert override is None and len(diffs) == 1 and "refs/heads/gitops/" in diffs[0], diffs
    # Live: a DeployKey bypass on any other ruleset drifts from its declared empty bypass.
    declared = lib.rulesets_by_name(lib.render_document(roster))
    live_doc = lib.render_document(roster)
    loop = next(r for r in live_doc["rulesets"] if r["name"] == "protected-refs-loop-branches")
    loop["bypass_actors"] = [dict(lib.BYPASS_ACTORS["DeployKey"])]
    diffs = lib.compare_ruleset_maps(declared, lib.rulesets_by_name(live_doc))
    assert len(diffs) == 1 and "protected-refs-loop-branches: bypass_actors must be empty" in diffs[0]


def test_the_deploy_key_read_pages_through_every_key() -> None:
    detector = _load_detector()
    page_one = [{"title": f"ro-{n}", "read_only": True} for n in range(100)]
    page_two = [{"title": "late-writer", "read_only": False}, {"title": "GITOPS_DEPLOY_KEY", "read_only": False}]
    stdout = json.dumps(page_one) + "\n" + json.dumps(page_two) + "\n"
    with mock.patch.object(
        detector.subprocess, "run", return_value=subprocess.CompletedProcess(["gh"], 0, stdout, "")
    ) as run:
        keys, err = detector.fetch_deploy_keys("o/r")
    argv = run.call_args.args[0]
    assert argv[:3] == ["gh", "api", "--paginate"] and argv[3].startswith("repos/o/r/keys")
    assert err == "" and keys is not None and len(keys) == 102
    lib = _load_lib()
    (finding,) = lib.deploy_key_findings(keys)
    assert "late-writer" in finding
    # A page that is not JSON, or pages that are not arrays, fail closed.
    assert detector._concatenated_pages("[1] {")[0] is None
    assert detector._concatenated_pages('{"a": 1}{"b": 2}') == (None, "paginated response was not arrays")
    assert detector._concatenated_pages("") == (None, "gh api returned no page")


def test_a_deploy_key_counts_as_write_enabled_unless_github_says_read_only() -> None:
    lib = _load_lib()
    writer = {"title": "GITOPS_DEPLOY_KEY", "read_only": False}
    assert lib.deploy_key_findings([writer]) == []
    for unknown in ({"title": "no-flag"}, {"title": "null-flag", "read_only": None}, {"title": "odd", "read_only": "no"}):
        (finding,) = lib.deploy_key_findings([writer, unknown])
        assert "2 write-enabled deploy keys" in finding and unknown["title"] in finding


def test_the_one_write_enabled_deploy_key_must_be_titled_gitops_deploy_key() -> None:
    lib = _load_lib()
    (finding,) = lib.deploy_key_findings([{"title": "laptop", "read_only": False}, {"title": "ro", "read_only": True}])
    assert "'laptop'" in finding and "'GITOPS_DEPLOY_KEY'" in finding
    assert lib.deploy_key_findings([{"title": "GITOPS_DEPLOY_KEY", "read_only": False}]) == []
    assert lib.deploy_key_findings([{"title": "ro", "read_only": True}]) == []


def test_fetch_live_rulesets_follows_each_listed_id() -> None:
    detector = _load_detector()
    answers = [
        ([{"id": 7, "name": "protected-refs"}], ""),
        (
            {
                "id": 7,
                "name": "protected-refs",
                "target": "branch",
                "enforcement": "active",
                "conditions": {"ref_name": {"include": ["refs/heads/main"], "exclude": []}},
                "rules": [{"type": "deletion"}],
                "bypass_actors": [],
            },
            "",
        ),
    ]

    def _fake(args, **kwargs):
        return answers.pop(0)

    with mock.patch.object(detector, "_gh_json", side_effect=_fake) as gh:
        live, err = detector.fetch_live_rulesets("o/r")
    assert err == ""
    assert gh.call_args_list[0].args[0] == ["repos/o/r/rulesets"]
    assert gh.call_args_list[1].args[0] == ["repos/o/r/rulesets/7"]
    assert live["protected-refs"]["rules"] == ["deletion"]
    assert live["protected-refs"]["conditions"]["ref_name"]["include"] == ["refs/heads/main"]


# --- steward Story 155.5 (CAP-165 amended 2026-11-29, ruling D20): the required-checks ruleset --------------------
#
# A blocking step blocks a merge only when a ruleset requires its check. The document names the Detectors and lint-types
# checks on main, with a bypass for the operator's repository role (marshal finalize's direct promote pushes). The
# check validates its shape and that each required check is a job of a tracked workflow that reports on every pull
# request: a path-filtered workflow reports no check on a PR its filter skips, and a required check that never
# reports holds that PR for good. The check never applies anything.

REQUIRED_PATH = REPO_ROOT / "docs" / "governance" / "rulesets" / "required-checks.json"
WORKFLOWS = REPO_ROOT / ".github" / "workflows"


def _required_doc() -> dict:
    return json.loads(REQUIRED_PATH.read_text(encoding="utf-8"))


def _contexts(doc: dict) -> list[str]:
    (ruleset,) = doc["rulesets"]
    (rule,) = [r for r in ruleset["rules"] if r["type"] == "required_status_checks"]
    return [c["context"] for c in rule["parameters"]["required_status_checks"]]


def test_required_checks_document_requires_detectors_and_lint_types_on_main() -> None:
    doc = _required_doc()
    (ruleset,) = doc["rulesets"]

    assert ruleset["target"] == "branch"
    assert ruleset["enforcement"] == "active"
    assert ruleset["conditions"]["ref_name"]["include"] == ["refs/heads/main"]
    assert _contexts(doc) == [
        "detectors",
        "lint-types",
        "cfe-regression-net-summary",
        "pages-summary",
        "pyforge-pip-install-summary",
        "pyforge-station-tests-summary",
        "marshal-local-recipes-seed-oracle-summary",
        "platform-ci-summary",
    ]
    assert {"actor_id": 5, "actor_type": "RepositoryRole", "bypass_mode": "always"} in ruleset["bypass_actors"]
    assert _load_lib().required_checks_findings(doc, WORKFLOWS) == []


def test_required_checks_document_lists_each_summary_check_beside_detectors_and_lint_types() -> None:
    """Story 241.1: the tracked ruleset lists each path-filtered workflow's summary check."""
    contexts = _contexts(_required_doc())
    assert contexts[:2] == ["detectors", "lint-types"]
    assert contexts[2:] == [
        "cfe-regression-net-summary",
        "pages-summary",
        "pyforge-pip-install-summary",
        "pyforge-station-tests-summary",
        "marshal-local-recipes-seed-oracle-summary",
        "platform-ci-summary",
    ]
    assert _load_lib().required_checks_findings(_required_doc(), WORKFLOWS) == []


def test_required_checks_without_an_operator_bypass_is_a_finding() -> None:
    doc = _required_doc()
    doc["rulesets"][0]["bypass_actors"] = []

    findings = _load_lib().required_checks_findings(doc, WORKFLOWS)

    assert any("operator" in f for f in findings), findings


def test_a_required_check_no_workflow_runs_is_a_finding() -> None:
    doc = _required_doc()
    rule = next(r for r in doc["rulesets"][0]["rules"] if r["type"] == "required_status_checks")
    rule["parameters"]["required_status_checks"].append({"context": "no-such-job"})

    findings = _load_lib().required_checks_findings(doc, WORKFLOWS)

    assert any("no-such-job" in f for f in findings), findings


def test_a_required_check_whose_workflow_filters_pull_request_by_path_is_a_finding(tmp_path: Path) -> None:
    workflows = tmp_path / "workflows"
    workflows.mkdir()
    (workflows / "detectors.yml").write_text(
        "name: Detectors\non:\n  pull_request:\n  push:\n    branches: [main]\njobs:\n  detectors:\n    runs-on: x\n",
        encoding="utf-8",
    )
    (workflows / "lint-types.yml").write_text(
        "name: Lint\non:\n  pull_request:\n    paths:\n      - 'src/**'\njobs:\n  lint-types:\n    runs-on: x\n",
        encoding="utf-8",
    )

    findings = _load_lib().required_checks_findings(_required_doc(), workflows)

    assert any("lint-types" in f and "paths" in f for f in findings), findings
    assert not any("detectors" in f for f in findings), findings


def test_the_check_exits_0_on_the_tracked_documents_and_1_on_a_bad_required_checks_fixture(tmp_path: Path) -> None:
    ok = subprocess.run(
        [sys.executable, str(DETECTOR_PATH), "--skip-live"], capture_output=True, text=True, check=False
    )
    assert ok.returncode == 0, ok.stdout + ok.stderr

    bad = _required_doc()
    bad["rulesets"][0]["bypass_actors"] = []
    fixture = tmp_path / "required-checks.json"
    fixture.write_text(json.dumps(bad), encoding="utf-8")
    red = subprocess.run(
        [sys.executable, str(DETECTOR_PATH), "--skip-live", "--required-checks", str(fixture)],
        capture_output=True,
        text=True,
        check=False,
    )
    assert red.returncode == 1, red.stdout + red.stderr
    assert "operator" in red.stdout
