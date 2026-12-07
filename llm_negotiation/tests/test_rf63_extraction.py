"""Issue #174 (RF-63): rule extraction from RF-62's run (thinking on), where the agents keep left.

RF-58's method (``extract_v2``, three runs of 15 sessions, a held-out quarter, kept in 2 of 3) on one source,
RF-62's design sessions. Approved by the user on 2026-12-07 with a cap of USD 0.10.
"""

from __future__ import annotations

import pytest

from negsim.configutil import REPO_ROOT
from negsim.extraction import experiment as X

RF58 = "configs/extraction/rf58_round1_head_on.yaml"
RF63 = "configs/extraction/rf63_round1_head_on_thinking.yaml"


@pytest.fixture(scope="module")
def rf63_plan():
    return X.plan(X.ExtractionConfig.load(RF63))


def test_rf63_is_rf58s_method_on_rf62s_run(rf63_plan):
    rf58, rf63 = X.ExtractionConfig.load(RF58), X.ExtractionConfig.load(RF63)
    assert list(rf63.sources) == ["runs/rf62_round1_head_on_thinking"]
    assert rf63.template == rf58.template == "extract_v2"
    for name in ("held_out_share", "sample_size", "agreement_min", "min_runs", "gate_required", "encounter_types"):
        assert getattr(rf63, name) == getattr(rf58, name), name
    assert len(rf63.run_seeds) == 3 and set(rf63.run_seeds).isdisjoint(rf58.run_seeds)
    assert {k: v for k, v in dict(rf63.llm).items()} == {k: v for k, v in dict(rf58.llm).items()}
    assert rf63.llm["client"] == "mock" and rf63.llm["thinking"] == "disabled"


def test_rf62s_design_sessions_pass_the_gate(rf63_plan):
    (head_on,) = rf63_plan.types
    assert head_on.gate["status"] == "passes" and (head_on.gate["resolved"], head_on.gate["n"]) == (45, 64)
    tables = head_on.tables
    assert (len(tables.main_sessions), len(tables.held_out_sessions), len(tables.failed_sessions)) == (34, 11, 19)


def test_the_cap_is_the_one_claude_md_records_for_issue_174():
    recorded = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    assert "**Approved for issue #174 only, 2026-12-07:**" in recorded
    assert "a cap of **USD 0.10** on that experiment's own calls\n     (`experiment_name: rf63_round1_head_on_thinking`" in recorded
    assert X.ExtractionConfig.load(RF63).budget["cap_usd"] == 0.10
