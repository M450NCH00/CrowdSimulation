"""Issue #171 (RF-62): RF-61's silent sessions (``llm_view_v2``) with DeepSeek's thinking mode on.

The second of the two steps the user chose on 2026-12-05; approved on 2026-12-06 with a cap of USD 3.50.
The config is RF-61's with only the name, the description, the llm block's thinking, reply cap and timeout
(as RF-53's stage 2 pilot) and the cap changed; every session is RF-61's, with the same people.
"""

from __future__ import annotations

from negsim.configutil import REPO_ROOT, load_yaml, resolve_path
from negsim.llm import BudgetedClient
from negsim.resolution import experiment as E

RF61 = "configs/resolution/rf61_round1_head_on_full_detail.yaml"
RF62 = "configs/resolution/rf62_round1_head_on_thinking.yaml"
PILOT = "configs/resolution/rf53_stage2_pilot_thinking.yaml"


def test_rf62_is_rf61_with_only_thinking_the_reply_cap_and_the_timeout_changed():
    rf61, rf62 = E.ResolutionConfig.load(RF61), E.ResolutionConfig.load(RF62)
    assert rf62.experiment_name == "rf62_round1_head_on_thinking" and rf62.conditions == ("silent",)
    assert (rf62.design, rf62.protocol, rf62.resolution_gate, rf62.templates, rf62.llm_view, rf62.factor_values) == (
        rf61.design, rf61.protocol, rf61.resolution_gate, rf61.templates, rf61.llm_view, rf61.factor_values)
    assert rf62.llm_view == "configs/resolution/llm_view_v2.yaml"
    changed = {"thinking": "enabled", "max_tokens": 16000, "timeout_s": 240.0}
    assert dict(rf62.llm) == {**dict(rf61.llm), **changed}
    assert rf62.llm_settings().thinking is True and rf61.llm_settings().thinking is False
    assert rf62.llm["client"] == "mock"
    assert {k: v for k, v in rf62.budget.items() if k != "cap_usd"} == {k: v for k, v in rf61.budget.items() if k != "cap_usd"}


def test_the_llm_block_is_rf53s_stage_2_pilots():
    rf62, pilot = E.ResolutionConfig.load(RF62), E.ResolutionConfig.load(PILOT)
    assert dict(rf62.llm) == dict(pilot.llm)


def test_every_rf62_session_is_rf61s_with_the_same_people():
    rf61 = {s.session_id: s for s in E.plan(E.ResolutionConfig.load(RF61)).sessions}
    rf62 = {s.session_id: s for s in E.plan(E.ResolutionConfig.load(RF62)).sessions}
    assert len(rf62) == 272 and set(rf62) == set(rf61)
    for key, session in rf62.items():
        theirs = rf61[key]
        assert dict(session.personas) == dict(theirs.personas) and session.cell == theirs.cell and session.repeat == theirs.repeat
        assert session.ethnicity == theirs.ethnicity and session.visibility == theirs.visibility


def test_the_paid_client_gets_the_long_timeout(monkeypatch):
    monkeypatch.setenv("DEEPSEEK_API_KEY", "sk-test-0123456789abcdef-NOT-A-REAL-KEY")  # nothing is sent
    client = E.make_client(E.ResolutionConfig.load(RF62), "deepseek")
    assert isinstance(client, BudgetedClient) and client.inner.timeout_s == 240.0


def test_the_cap_is_the_one_claude_md_records_for_issue_171():
    recorded = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    assert "**Approved for issue #171 only, 2026-12-06:**" in recorded
    assert "a cap of **USD 3.50** on that experiment's own calls\n     (`experiment_name: rf62_round1_head_on_thinking`" in recorded
    assert load_yaml(resolve_path(RF62))["budget"]["cap_usd"] == 3.50


# --- the analysis (negsim.human_targets.thinking) ------------------------------------------------------


def test_the_analysis_compares_rf61_with_rf62_and_leaves_rf61s_unchanged():
    from negsim.human_targets import full_detail as D
    from negsim.human_targets import thinking as T

    rf61, rf62 = E.ResolutionConfig.load(RF61), E.ResolutionConfig.load(RF62)
    assert (T.BEFORE[1], T.AFTER[1]) == (rf61.experiment_name, rf62.experiment_name)
    assert T.BEFORE[1] == D.AFTER[1]  # RF-62's "before" is RF-61's "after"
    # RF-61's own analysis keeps its defaults (issue #169's outputs and title).
    assert D.compare.__defaults__ == (D.BEFORE, D.AFTER) and D.markdown.__defaults__[-1] == D.TITLE
    assert D.TITLE == "# Full detail out to 10 m: RF-57 run 1 against RF-61 (issue #169)"
