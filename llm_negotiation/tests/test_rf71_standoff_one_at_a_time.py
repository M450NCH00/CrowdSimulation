"""Issue #193 (RF-71): the stand-off re-ask (#190) with re-asks one at a time (#178), on round 2's passage.

RF-70: asked at the same moment on the same state, both agents chose to go in 28 of 46 stand-offs. With RF-65's
``reask_one_at_a_time``, one is asked now and the other ``reask_delay_s`` later, so the second sees the first one's
move. No new code: the config combines two built options.
"""

from __future__ import annotations

from dataclasses import replace

from negsim.configutil import REPO_ROOT, load_yaml, resolve_path
from negsim.resolution import experiment as E
from test_encounter_protocol import session_on
from test_rf70_standoff_reask import CASE, STANDOFF, STAY, V12, WAIT_A, WAIT_B

RF70 = "configs/resolution/rf70_round2_passage_standoff.yaml"
RF71 = "configs/resolution/rf71_round2_passage_standoff_one_at_a_time.yaml"
BOTH = replace(STANDOFF, reask_one_at_a_time=True, reask_delay_s=1.0)


def test_rf71_is_rf70_with_only_the_reask_options_the_name_and_the_cap_changed():
    rf70, rf71 = E.ResolutionConfig.load(RF70), E.ResolutionConfig.load(RF71)
    assert rf71.experiment_name == "rf71_round2_passage_standoff_one_at_a_time" and rf71.conditions == ("silent",)
    assert rf71.protocol.reask_one_at_a_time and rf71.protocol.reask_delay_s == 1.0 and rf71.protocol.standoff_reask_s == 1.0
    assert replace(rf71.protocol, reask_one_at_a_time=False) == rf70.protocol
    assert (rf71.design, rf71.resolution_gate, rf71.templates, rf71.llm_view, rf71.factor_values, dict(rf71.llm)) == (
        rf70.design, rf70.resolution_gate, rf70.templates, rf70.llm_view, rf70.factor_values, dict(rf70.llm))
    assert rf71.llm["client"] == "mock" and rf71.llm["thinking"] == "disabled"
    assert {k: v for k, v in rf71.budget.items() if k != "cap_usd"} == {k: v for k, v in rf70.budget.items() if k != "cap_usd"}
    assert {s.session_id for s in E.plan(rf71).sessions} == {s.session_id for s in E.plan(rf70).sessions}  # the run order is shuffled per experiment


def test_at_a_standoff_the_two_are_asked_a_second_apart():
    """RF-69's recorded stand-off (both wait): RF-70 asks both at 2.1 s; RF-71 asks one, and the other 1 s later."""
    a, b = CASE["agents"]
    answers = {a: [WAIT_A, *[STAY] * 5], b: [WAIT_B, *[STAY] * 5]}
    _, together, _ = session_on(CASE, "silent", answers, settings=STANDOFF, core=V12, first_asked=a)
    _, apart, _ = session_on(CASE, "silent", answers, settings=BOTH, core=V12, first_asked=a, reask_first=b)
    first_two = lambda record: [p for p in record["decision_points"] if p["number"] == 2]  # noqa: E731
    t = first_two(together)
    assert len(t) == 2 and t[0]["time_s"] == t[1]["time_s"] and all("standoff" in p["trigger_reasons"] for p in t)
    s = first_two(apart)
    assert [p["agent_id"] for p in s] == [b, a]  # the one drawn first, then the other
    assert s[1]["time_s"] - s[0]["time_s"] == 1.0 or abs(s[1]["time_s"] - s[0]["time_s"] - 1.0) < 1e-6
    assert "standoff" in s[0]["trigger_reasons"] and s[1].get("deferred_s") is not None


def test_the_cap_matches_claude_md():
    recorded = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    cap = load_yaml(resolve_path(RF71))["budget"]["cap_usd"]
    if "**Approved for issue #193 only" not in recorded:
        assert cap == 0.0  # no paid call before the approval is recorded
    else:
        assert f"**USD {cap:.2f}** on that experiment's own calls" in recorded
        assert "`experiment_name: rf71_round2_passage_standoff_one_at_a_time`" in recorded
