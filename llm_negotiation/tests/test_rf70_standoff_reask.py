"""Issue #190 (RF-70): ask again when both people stand still waiting for each other (protocol point 3a).

RF-69 (#189): in 12 of its 48 deadlocks both agents stepped aside and stood still ``until: other_passes``. At zero
speed no conflict is predicted, so D5's "the conflict still matters" was false, nobody was asked again, and the
scenario's 3 s deadlock window ended the encounter. ``protocol.standoff_reask_s`` (off by default) asks every member
again once all who have not arrived have been still that long, whatever is predicted. Every earlier config and record
behaves and reads as before.
"""

from __future__ import annotations

import json
from dataclasses import replace

import pytest

from negsim.configutil import PACKAGE_ROOT, REPO_ROOT, ConfigError, load_yaml, resolve_path
from negsim.resolution import experiment as E
from negsim.resolution import protocol as P
from negsim.resolution.prompt import CoreTemplate
from test_encounter_protocol import STORE, points_of, session_on

RF68 = "configs/resolution/rf68_round2_passage_from_ends.yaml"
RF70 = "configs/resolution/rf70_round2_passage_standoff.yaml"
CASE = STORE.get("bottleneck_717becf7", 1)  # rf68_passage_v2: 2 m and 2 m from the stretch's ends, 8 m apart
V12 = CoreTemplate.load("resolve_v12")
PROTOCOL = E.ResolutionConfig.load(RF68).protocol  # silent, turn-taking, keep_line_replan, 6 decision points
STANDOFF = replace(PROTOCOL, standoff_reask_s=1.0)


def answer(*steps):
    return json.dumps({"intent": "Wait.", "steps": list(steps), "reason": "r"})


# RF-69's first replies in one of its 12 stand-offs nobody was asked about (`S_bottleneck_717becf7_69e0f9de_r1`, this
# case, a deadlock at 4.1 s after the two first decision points), word for word but for the shortened reasons.
WAIT_A = json.dumps({"intent": "Step aside before the narrow section and let the man pass, then continue on my way.",
                     "steps": [{"start": "now", "speed_mps": 1.30, "sidestep": {"to": "right", "metres": 0.55}},
                               {"speed_mps": 0, "until": "other_passes"},
                               {"speed_mps": 0.50, "sidestep": {"to": "left", "metres": 0.55}},
                               {"speed_mps": 1.30, "until": "i_am_out_of_the_stretch"}],
                     "reason": "The passage narrows to 0.80 m, too tight for both of us to pass."})
WAIT_B = json.dumps({"intent": "Yield to the woman coming the other way by moving to the left side and waiting before the narrow stretch.",
                     "steps": [{"start": "now", "speed_mps": 1.0, "turn": {"to": "left", "degrees": 30},
                                "sidestep": {"to": "left", "metres": 0.55}},
                               {"speed_mps": 0.0, "until": "other_passes"}],
                     "reason": "The passage narrows ahead to 0.80 m, too narrow for both of us to pass comfortably."})
STAY = answer({"speed_mps": 0.0, "until": "other_passes"})
GO = answer({"speed_mps": 1.0, "sidestep": {"to": "left", "metres": 0.55}}, {"speed_mps": 1.3, "until": "i_am_out_of_the_stretch"})
WALK_ON = answer({"speed_mps": 1.2, "until": "other_passes"})


def run(answers, settings):
    a, b = CASE["agents"]
    return session_on(CASE, "silent", answers, settings=settings, core=V12, first_asked=a)


# --- the settings ----------------------------------------------------------------------------------


def test_the_option_is_off_by_default_and_left_out_of_the_record():
    default = P.ProtocolSettings()
    assert default.standoff_reask_s is None and "standoff_reask_s" not in default.as_dict()
    assert "standoff_reask_s" not in PROTOCOL.as_dict()
    assert P.ProtocolSettings.from_mapping({"standoff_reask_s": 1.0}).as_dict()["standoff_reask_s"] == 1.0
    assert P.ProtocolSettings.from_mapping({"standoff_reask_s": None}).standoff_reask_s is None
    for bad in (0, -1.0, "1", True):
        with pytest.raises(ConfigError):
            P.ProtocolSettings(standoff_reask_s=bad)
    with pytest.raises(ConfigError):
        P.ProtocolSettings.from_mapping({"standoff_reask_s": 0})


def test_every_earlier_resolution_config_leaves_it_off():
    for path in sorted((PACKAGE_ROOT / "configs" / "resolution").glob("*.yaml")):
        raw = load_yaml(path)
        if not E.is_resolution_config(raw) or path.name in ("rf70_round2_passage_standoff.yaml",  # issue #193: RF-71 uses it too
                                                         "rf71_round2_passage_standoff_one_at_a_time.yaml",
                                                         "rf72_round2_passage_talk.yaml",  # issue #195: RF-70's, talk
                                                         "rf73_round2_passage_make_way.yaml",  # issue #199
                                                         "rf73_round2_passage_inside_make_way.yaml",  # issue #199
                                                         "rf73_round2_passage_standoff_baseline.yaml",  # issue #199: RF-70's, new model
                                                         "rf21_round3_overtaking_screening.yaml",  # issue #77: RF-72's set-up
                                                         "rf74_round2_passage_make_way_one_first.yaml",  # issue #200: RF-73's
                                                         "rf75_round3_overtaking_free_choice.yaml"):  # issue #201: RF-21's
            continue
        assert E.ResolutionConfig.load(path).protocol.standoff_reask_s is None, path.name


def test_it_must_be_shorter_than_the_deadlock_window():
    a, b = CASE["agents"]
    with pytest.raises(ConfigError, match="deadlock window"):
        session_on(CASE, "silent", {}, settings=replace(PROTOCOL, standoff_reask_s=3.0), core=V12, first_asked=a)


# --- the protocol ----------------------------------------------------------------------------------


def test_without_the_option_a_mutual_wait_is_never_asked_about():
    """RF-69's gap, reproduced from its own replies: both wait, nobody is asked again, a deadlock at 4.1 s."""
    a, b = CASE["agents"]
    _, record, _ = run({a: WAIT_A, b: WAIT_B}, PROTOCOL)
    assert record["encounter"]["end"]["reason"] == "deadlock" and record["encounter"]["end"]["time_s"] == pytest.approx(4.1)
    assert [p["number"] for p in record["decision_points"]] == [1, 1]


def test_with_the_option_both_are_asked_again_after_a_second_still():
    a, b = CASE["agents"]
    _, record, _ = run({a: WAIT_A, b: WAIT_B}, STANDOFF)
    assert record["protocol"]["standoff_reask_s"] == 1.0
    again = [p for p in record["decision_points"] if p["number"] > 1]
    assert again[0]["trigger_reasons"] == ["standoff"] and again[1]["trigger_reasons"] == ["standoff"]
    assert {again[0]["agent_id"], again[1]["agent_id"]} == {a, b} and again[0]["time_s"] == again[1]["time_s"]
    # Before the 3 s deadlock window: they stepped aside, stood still, and are asked 1 s later.
    assert 1.0 < again[0]["time_s"] < 4.1
    # Answering the same again, they stand still again and are asked again; the deadlock comes later than without it.
    assert sum("standoff" in p["trigger_reasons"] for p in record["decision_points"]) >= 4
    assert record["encounter"]["end"]["time_s"] > 4.1


def test_a_standoff_reask_lets_one_of_them_go():
    a, b = CASE["agents"]
    _, record, _ = run({a: [WAIT_A, *[GO] * 5], b: [WAIT_B, *[STAY] * 5]}, STANDOFF)
    assert record["encounter"]["end"]["reason"] == "passed"
    assert [p["trigger_reasons"] for p in record["decision_points"][2:4]] == [["standoff"], ["standoff"]]


def test_one_standing_still_while_the_other_walks_is_not_a_standoff():
    a, b = CASE["agents"]
    _, record, _ = run({a: WAIT_A, b: WALK_ON}, STANDOFF)
    assert not any("standoff" in p["trigger_reasons"] for p in record["decision_points"])


def test_first_prompts_are_unchanged_by_the_option():
    a, b = CASE["agents"]
    _, on, _ = run({a: WAIT_A, b: WAIT_B}, STANDOFF)
    _, off, _ = run({a: WAIT_A, b: WAIT_B}, PROTOCOL)
    firsts = lambda record: [(p["agent_id"], p["step"], p["trigger_reasons"]) for p in record["decision_points"] if p["number"] == 1]  # noqa: E731
    assert firsts(on) == firsts(off)


# --- the experiment layer --------------------------------------------------------------------------


def test_rf70_is_rf68_with_only_the_option_the_name_and_the_cap_changed():
    rf68, rf70 = E.ResolutionConfig.load(RF68), E.ResolutionConfig.load(RF70)
    assert rf70.experiment_name == "rf70_round2_passage_standoff" and rf70.conditions == ("silent",)
    assert rf70.protocol.standoff_reask_s == 1.0
    assert replace(rf70.protocol, standoff_reask_s=None) == rf68.protocol
    assert (rf70.design, rf70.resolution_gate, rf70.templates, rf70.llm_view, rf70.factor_values, dict(rf70.llm)) == (
        rf68.design, rf68.resolution_gate, rf68.templates, rf68.llm_view, rf68.factor_values, dict(rf68.llm))
    assert rf70.llm["client"] == "mock"
    assert {k: v for k, v in rf70.budget.items() if k != "cap_usd"} == {k: v for k, v in rf68.budget.items() if k != "cap_usd"}


def test_the_cap_matches_claude_md():
    recorded = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    cap = load_yaml(resolve_path(RF70))["budget"]["cap_usd"]
    if "**Approved for issue #190 only" not in recorded:
        assert cap == 0.0  # no paid call before the approval is recorded
    else:
        assert f"**USD {cap:.2f}** on that experiment's own calls" in recorded
        assert "`experiment_name: rf70_round2_passage_standoff`" in recorded
