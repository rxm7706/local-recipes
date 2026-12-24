"""``kedro-dagster``'s two pipeline hook ops, run in one process against atlas's own hooks (Story 6.3, ATLAS-REQ-12).

``kedro-dagster`` fires ``before_pipeline_run`` and ``after_pipeline_run`` from two ops of the job it translates, and
its after-op passes ``run_results=None`` where Kedro passes ``run_result``. pluggy refuses an implementation that
declares an argument the call lacks, so a hook that names ``run_result`` fails that op. These tests run the ops
``kedro-dagster`` itself builds from atlas's project, not a copy of its call.

They also hold what atlas's own jobs run: ``build_definitions`` makes each job a selection of node ops, so no job
atlas defines holds either hook op, and on a Dagster run of an atlas job no pipeline hook fires.
"""

from __future__ import annotations

import dagster as dg
import pytest
from kedro.framework.project import settings
from kedro_dagster import KedroProjectTranslator
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import InMemorySpanExporter
from opentelemetry.trace import StatusCode

from pyforge.atlas.admission import RunAdmissionHooks
from pyforge.atlas.observability import AtlasObservabilityHooks
from pyforge.atlas.orchestration import definitions as D


@pytest.fixture(scope="module")
def translated_job() -> dg.JobDefinition:
    """The one job ``kedro-dagster`` translates from atlas's project, the base ``build_definitions`` selects from."""
    translator = KedroProjectTranslator(env=D.DEFAULT_ENV, project_path=D.PROJECT_PATH)
    translator.initialize_kedro()
    (job,) = [job for name, job in translator.to_dagster().named_jobs.items() if name.endswith("__default__")]
    return job


def _hook_ops(job: dg.JobDefinition) -> list[str]:
    return sorted(node.name for node in job.graph.nodes if D._is_hook_op(node.name))  # noqa: SLF001 -- the glue's own test of a hook op's name


def _failures(result: dg.ExecuteInProcessResult) -> list[str]:
    """Each failed step with the chain of errors under it, innermost last."""
    lines = []
    for event in result.all_events:
        if not event.is_step_failure:
            continue
        error = event.event_specific_data.error
        chain = []
        while error is not None:
            chain.append(f"{error.cls_name}: {' '.join((error.message or '').split())}")
            error = error.cause
        lines.append(f"{event.step_key}: " + " <- ".join(chain))
    return lines


def test_the_two_hook_ops_run_atlas_hooks_to_the_end(translated_job, tmp_path, monkeypatch):
    """The before-op and the after-op succeed; the span they open is closed and the locks they take are released.

    The observability hook that ``settings.HOOKS`` registers is the one the ops reach, so its spans are captured by
    giving that instance a provider with an in-memory exporter for the length of the test. Admission's locks go to a
    folder of the test, not to the project's own.
    """
    (observability,) = [hook for hook in settings.HOOKS if isinstance(hook, AtlasObservabilityHooks)]
    (admission,) = [hook for hook in settings.HOOKS if isinstance(hook, RunAdmissionHooks)]
    exporter = InMemorySpanExporter()
    provider = TracerProvider()
    provider.add_span_processor(SimpleSpanProcessor(exporter))
    monkeypatch.setattr(observability, "_provider", provider)
    monkeypatch.setattr(observability, "_tracer_cache", None)
    monkeypatch.setenv("PYFORGE_ATLAS_LOCK_ROOT", str(tmp_path))

    after_op, before_op = _hook_ops(translated_job)
    assert (before_op.split("_pipeline_run_hook")[0], after_op.split("_pipeline_run_hook")[0]) == ("before", "after")

    # One run for each op, in the order a whole job runs them: selected together they share no edge (the node ops
    # between them are left out), and Dagster then runs the after-op first.
    def outstanding() -> int:
        return sum(len(stack) for stack in admission._tickets.values())  # noqa: SLF001 -- the hook's own record of what it holds

    assert outstanding() == 0
    with dg.DagsterInstance.ephemeral() as instance:
        for op, held_after in ((before_op, 1), (after_op, 0)):
            result = translated_job.execute_in_process(op_selection=[op], raise_on_error=False, instance=instance)
            assert result.success, _failures(result)
            assert outstanding() == held_after, f"after {op}"

    (span,) = [span for span in exporter.get_finished_spans() if span.name == "pipeline_run"]
    assert span.status.status_code is not StatusCode.ERROR
    assert span.attributes["pyforge.pipeline"] == "__default__"


def test_no_job_atlas_defines_holds_a_pipeline_hook_op(translated_job):
    """What runs today: the translated job holds the two hook ops, and none of atlas's jobs selects them.

    So a Dagster run of an atlas job takes no admission lock and opens no pipeline span. Adding the hook ops to a job
    is not a one-line change: ``kedro-dagster`` builds one pair of hook ops for each ``jobs:`` entry of
    ``conf/base/dagster.yml``, over that entry's pipeline. Atlas declares one entry, ``__default__``, and admission
    locks every output of the pipeline it is handed.
    """
    assert len(_hook_ops(translated_job)) == 2

    holders = {job.name: ops for job in D.defs.jobs if (ops := _hook_ops(D.defs.resolve_job_def(job.name)))}
    assert holders == {}, (
        "a job atlas defines now runs a pipeline hook op. Decide first what admission may lock for a job that runs "
        "part of the pipeline, then correct the comments in orchestration/definitions.py and settings.py and the "
        f"deferral row DW-atlas-6-3: {holders}"
    )
