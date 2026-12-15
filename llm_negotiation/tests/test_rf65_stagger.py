"""Issue #178 (RF-65): re-asks one at a time (protocol point 5b), and RF-65's config.

The user's design of 2026-12-07: when two or more people are due to be asked again at the same step, one
is asked now and the others ``reask_delay_s`` (1.0 s) later, so they see the first one's new move; first
decision points are unchanged; who goes first is drawn per session. Off by default: every earlier config
and record behaves and reads as before.
"""

from __future__ import annotations

import json
from collections import Counter
from dataclasses import replace

import pytest

from negsim.configutil import REPO_ROOT, ConfigError, load_yaml, resolve_path
from negsim.resolution import execute as X
from negsim.resolution import experiment as E
from negsim.resolution import protocol as P
from negsim.resolution.prompt import CoreTemplate
from test_encounter_protocol import HEAD_ON, points_of, session_on

RF62 = "configs/resolution/rf62_round1_head_on_thinking.yaml"
RF65 = "configs/resolution/rf65_round1_head_on_stagger.yaml"
V9 = CoreTemplate.load("resolve_v9")
TURN = P.ProtocolSettings(execution=X.EXECUTION_KEEP_LINE_REPLAN, max_decision_points=6, exchange=P.EXCHANGE_TURN_TAKING)
STAGGER = replace(TURN, reask_one_at_a_time=True)


def answer(*steps):
    return json.dumps({"message": "", "signal": "none", "intent": "Pass.", "steps": list(steps), "reason": "r"})


WALK = {"speed_mps": 1.3, "until": "other_passes"}


def side(to):
    return answer({"speed_mps": 1.3, "sidestep": {"to": to, "metres": 0.4}}, WALK)


# Both step towards the same wall: their plans fail, and both are due to be asked again at once.
DANCE_A, DANCE_B = [side("right"), side("left"), side("right"), side("left")], [side("left"), side("right"), side("left"), side("right")]


# --- the settings ----------------------------------------------------------------------------------


def test_the_option_is_off_by_default_and_left_out_of_the_record():
    default = P.ProtocolSettings()
    assert not default.reask_one_at_a_time and default.reask_delay_s == 1.0
    assert "reask_one_at_a_time" not in default.as_dict() and "reask_delay_s" not in default.as_dict()
    assert "reask_one_at_a_time" not in TURN.as_dict()
    on = P.ProtocolSettings.from_mapping({"reask_one_at_a_time": True, "reask_delay_s": 0.5}).as_dict()
    assert on["reask_one_at_a_time"] is True and on["reask_delay_s"] == 0.5
    with pytest.raises(ConfigError):
        P.ProtocolSettings(reask_one_at_a_time="yes")
    with pytest.raises(ConfigError):
        P.ProtocolSettings.from_mapping({"reask_one_at_a_time": True, "reask_delay_s": 0})


def test_every_earlier_resolution_config_leaves_it_off():
    from negsim.configutil import PACKAGE_ROOT

    for path in sorted((PACKAGE_ROOT / "configs" / "resolution").glob("*.yaml")):
        raw = load_yaml(path)
        if not E.is_resolution_config(raw) or path.name in ("rf65_round1_head_on_stagger.yaml",  # issue #193: RF-71 uses it too
                                                         "rf71_round2_passage_standoff_one_at_a_time.yaml",
                                                         "rf74_round2_passage_make_way_one_first.yaml",  # issue #200
                                                         "rf75_round3_overtaking_free_choice.yaml"):  # issue #201
            continue
        assert not E.ResolutionConfig.load(path).protocol.reask_one_at_a_time, path.name


def test_reask_first_needs_the_option_and_one_of_the_pair():
    a, b = HEAD_ON["agents"]
    with pytest.raises(ConfigError):
        session_on(HEAD_ON, "silent", {}, settings=TURN, core=V9, first_asked=a, reask_first=a)
    with pytest.raises(ConfigError):
        session_on(HEAD_ON, "silent", {}, settings=STAGGER, core=V9, first_asked=a, reask_first=99)


# --- the protocol ----------------------------------------------------------------------------------


def _reasks_by_step(record):
    found = Counter()
    for point in record["decision_points"]:
        if point["number"] > 1:
            found[point["step"]] += 1
    return found


def test_without_the_option_both_are_asked_again_at_the_same_step():
    a, b = HEAD_ON["agents"]
    _, record, _ = session_on(HEAD_ON, "silent", {a: DANCE_A, b: DANCE_B}, settings=TURN, core=V9, first_asked=a)
    assert max(_reasks_by_step(record).values()) == 2
    assert all("deferred_s" not in p for p in record["decision_points"]) and "reask_first" not in record["encounter"]


def test_with_the_option_one_is_asked_again_now_and_the_other_a_second_later():
    a, b = HEAD_ON["agents"]
    _, record, _ = session_on(HEAD_ON, "silent", {a: DANCE_A, b: DANCE_B}, settings=STAGGER, core=V9, first_asked=a, reask_first=b)
    assert record["encounter"]["reask_first"] == b and record["protocol"]["reask_one_at_a_time"] is True
    # The first decision point is as before: both at the trigger's step.
    assert [p["number"] for p in record["decision_points"][:2]] == [1, 1]
    assert record["decision_points"][0]["step"] == record["decision_points"][1]["step"]
    # Never two re-asks at one step.
    assert set(_reasks_by_step(record).values()) == {1}
    reasks = [p for p in record["decision_points"] if p["number"] > 1]
    assert reasks[0]["agent_id"] == b and "deferred_s" not in reasks[0]
    waited = next(p for p in reasks if p["agent_id"] == a)
    assert waited["deferred_s"] == pytest.approx(1.0) and waited["time_s"] - reasks[0]["time_s"] == pytest.approx(1.0)
    assert waited["trigger_reasons"]  # the reasons it was due for are kept
    # The one put off sees the other's new move: b's second plan has begun by then.
    assert points_of(record, a)[1]["time_s"] > points_of(record, b)[1]["time_s"]


def test_first_prompts_are_never_put_off():
    a, b = HEAD_ON["agents"]
    _, on, _ = session_on(HEAD_ON, "silent", {a: DANCE_A, b: DANCE_B}, settings=STAGGER, core=V9, first_asked=a, reask_first=a)
    _, off, _ = session_on(HEAD_ON, "silent", {a: DANCE_A, b: DANCE_B}, settings=TURN, core=V9, first_asked=a)
    firsts = lambda record: [(p["agent_id"], p["step"], p["turn"]) for p in record["decision_points"] if p["number"] == 1]  # noqa: E731
    assert firsts(on) == firsts(off)


# --- the experiment layer --------------------------------------------------------------------------


def test_rf65_is_rf62_with_only_the_option_the_name_and_the_cap_changed():
    rf62, rf65 = E.ResolutionConfig.load(RF62), E.ResolutionConfig.load(RF65)
    assert rf65.experiment_name == "rf65_round1_head_on_stagger" and rf65.conditions == ("silent",)
    assert rf65.protocol.reask_one_at_a_time and rf65.protocol.reask_delay_s == 1.0
    assert replace(rf65.protocol, reask_one_at_a_time=False) == rf62.protocol
    assert (rf65.design, rf65.resolution_gate, rf65.templates, rf65.llm_view, rf65.factor_values, dict(rf65.llm)) == (
        rf62.design, rf62.resolution_gate, rf62.templates, rf62.llm_view, rf62.factor_values, dict(rf62.llm))
    assert rf65.llm["client"] == "mock"
    assert {k: v for k, v in rf65.budget.items() if k != "cap_usd"} == {k: v for k, v in rf62.budget.items() if k != "cap_usd"}


def test_every_rf65_session_is_rf62s_and_who_goes_first_is_drawn_per_session():
    rf62 = {s.session_id: s for s in E.plan(E.ResolutionConfig.load(RF62)).sessions}
    rf65 = E.plan(E.ResolutionConfig.load(RF65)).sessions
    assert len(rf65) == 272 and {s.session_id for s in rf65} == set(rf62)
    for session in rf65:
        theirs = rf62[session.session_id]
        assert dict(session.personas) == dict(theirs.personas) and session.cell == theirs.cell and session.repeat == theirs.repeat
    drawn = [E.reask_first(s) for s in rf65]
    assert drawn == [E.reask_first(s) for s in rf65]  # reproducible
    assert all(first in s.agents for first, s in zip(drawn, rf65))
    share = sum(first == s.agents[0] for first, s in zip(drawn, rf65)) / len(rf65)
    assert 0.4 < share < 0.6, share


def test_the_cap_matches_claude_md():
    recorded = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    cap = load_yaml(resolve_path(RF65))["budget"]["cap_usd"]
    if "**Approved for issue #178 only" not in recorded:
        assert cap == 0.0  # no paid call before the approval is recorded
    else:
        assert f"**USD {cap:.2f}** on that experiment's own calls" in recorded
        assert "`experiment_name: rf65_round1_head_on_stagger`" in recorded


# --- the analysis (negsim.human_targets.stagger) -------------------------------------------------------


def test_the_analysis_compares_rf62_with_rf65_and_leaves_rf62s_unchanged():
    from negsim.human_targets import stagger as G
    from negsim.human_targets import thinking as T

    rf62, rf65 = E.ResolutionConfig.load(RF62), E.ResolutionConfig.load(RF65)
    assert (G.BEFORE[1], G.AFTER[1]) == (rf62.experiment_name, rf65.experiment_name)
    assert G.BEFORE[1] == T.AFTER[1]  # RF-65's "before" is RF-62's "after"
    assert T.TITLE == "# Thinking mode on: RF-61 against RF-62 (issue #171)"  # RF-62's own analysis unchanged
