"""Issue #195 (RF-72): RF-70's 128 passage sessions in the talk condition.

RF-72's config must be RF-70's but for the name, the description, the cap and the condition (talk in place of silent),
so that the two runs pair session by session (the session ids differ only in the condition's prefix), and its cap must
match what `CLAUDE.md` records for #195.
"""

from __future__ import annotations

from negsim.configutil import REPO_ROOT, load_yaml, resolve_path
from negsim.resolution import experiment as E

RF70 = "configs/resolution/rf70_round2_passage_standoff.yaml"
RF72 = "configs/resolution/rf72_round2_passage_talk.yaml"


def test_rf72_is_rf70_in_the_talk_condition():
    rf70, rf72 = E.ResolutionConfig.load(RF70), E.ResolutionConfig.load(RF72)
    assert rf72.experiment_name == "rf72_round2_passage_talk"
    assert rf70.conditions == ("silent",) and rf72.conditions == ("talk",)
    assert rf72.protocol == rf70.protocol
    assert rf72.protocol.exchange == "turn_taking" and rf72.protocol.always_heard and rf72.protocol.standoff_reask_s == 1.0
    assert (rf72.design, rf72.templates, rf72.llm_view, rf72.factor_values, dict(rf72.llm)) == (
        rf70.design, rf70.templates, rf70.llm_view, rf70.factor_values, dict(rf70.llm))
    # the gate's threshold is RF-70's; only its reason's wording names the condition
    assert rf72.resolution_gate["plan_only_resolved_min"] == rf70.resolution_gate["plan_only_resolved_min"] == 0.50
    assert rf72.llm["client"] == "mock" and rf72.llm["thinking"] == "disabled"
    assert {k: v for k, v in rf72.budget.items() if k != "cap_usd"} == {k: v for k, v in rf70.budget.items() if k != "cap_usd"}


def test_the_sessions_pair_one_to_one_with_rf70s():
    """Same cases, cells, repeats and people; only the condition (and so the id's prefix) differs."""
    rf70 = {s.session_id[2:]: s for s in E.plan(E.ResolutionConfig.load(RF70)).sessions}
    rf72 = {s.session_id[2:]: s for s in E.plan(E.ResolutionConfig.load(RF72)).sessions}
    assert len(rf72) == 128 and set(rf72) == set(rf70)
    for key, talk in rf72.items():
        silent = rf70[key]
        assert talk.session_id.startswith("T_") and silent.session_id.startswith("S_")
        assert (talk.condition, silent.condition) == ("talk", "silent")
        assert (talk.case_id, talk.cell, talk.repeat, talk.geometry, talk.personas) == (
            silent.case_id, silent.cell, silent.repeat, silent.geometry, silent.personas)


def test_the_cap_matches_claude_md():
    recorded = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    cap = load_yaml(resolve_path(RF72))["budget"]["cap_usd"]
    if "**Approved for issue #195 only" not in recorded:
        assert cap == 0.0  # no paid call before the approval is recorded
    else:
        assert f"**USD {cap:.2f}** on that experiment's own calls" in recorded
        assert "`experiment_name: rf72_round2_passage_talk`" in recorded
