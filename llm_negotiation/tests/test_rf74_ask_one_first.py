"""Issue #200 (RF-74): ask one person first. ``protocol.first_ask_one_at_a_time`` holds back all but one of the
members due their first decision point at the same step, for ``reask_delay_s`` (protocol point 5c); with
``reask_one_at_a_time`` (issue #178) every question is then asked one person at a time. The config is RF-73's
make-way run from the two ends with both options on."""

from __future__ import annotations

import json
from dataclasses import replace

import pytest

from negsim.configutil import PACKAGE_ROOT, REPO_ROOT, ConfigError, load_yaml, resolve_path
from negsim.resolution import execute as X
from negsim.resolution import experiment as E
from negsim.resolution import protocol as P
from negsim.resolution.prompt import CoreTemplate
from test_encounter_protocol import HEAD_ON, session_on

RF73 = "configs/resolution/rf73_round2_passage_make_way.yaml"
RF74 = "configs/resolution/rf74_round2_passage_make_way_one_first.yaml"
V9 = CoreTemplate.load("resolve_v9")
TURN = P.ProtocolSettings(execution=X.EXECUTION_KEEP_LINE_REPLAN, max_decision_points=6, exchange=P.EXCHANGE_TURN_TAKING)
STAGGER = replace(TURN, reask_one_at_a_time=True)
ONE_FIRST = replace(STAGGER, first_ask_one_at_a_time=True)


def answer(*steps):
    return json.dumps({"message": "", "signal": "none", "intent": "Pass.", "steps": list(steps), "reason": "r"})


WALK = {"speed_mps": 1.3, "until": "other_passes"}


def side(to):
    return answer({"speed_mps": 1.3, "sidestep": {"to": to, "metres": 0.4}}, WALK)


DANCE_A, DANCE_B = [side("right"), side("left"), side("right"), side("left")], [side("left"), side("right"), side("left"), side("right")]


def firsts(record):
    return [p for p in record["decision_points"] if p["number"] == 1]


# --- the settings ----------------------------------------------------------------------------------


def test_the_option_is_off_by_default_and_left_out_of_the_record():
    default = P.ProtocolSettings()
    assert not default.first_ask_one_at_a_time
    assert "first_ask_one_at_a_time" not in default.as_dict() and "first_ask_one_at_a_time" not in STAGGER.as_dict()
    on = P.ProtocolSettings.from_mapping({"reask_one_at_a_time": True, "first_ask_one_at_a_time": True}).as_dict()
    assert on["first_ask_one_at_a_time"] is True and on["reask_one_at_a_time"] is True
    with pytest.raises(ConfigError):
        P.ProtocolSettings(reask_one_at_a_time=True, first_ask_one_at_a_time="yes")
    with pytest.raises(ConfigError):  # needs re-asks one at a time too: one person first, everywhere
        P.ProtocolSettings.from_mapping({"first_ask_one_at_a_time": True})


def test_every_earlier_resolution_config_leaves_it_off():
    for path in sorted((PACKAGE_ROOT / "configs" / "resolution").glob("*.yaml")):
        raw = load_yaml(path)
        # issue #201: RF-75 asks one person first too (the user's standing decision of 2026-12-15)
        if not E.is_resolution_config(raw) or path.name.startswith(("rf74_", "rf75_")):
            continue
        assert not E.ResolutionConfig.load(path).protocol.first_ask_one_at_a_time, path.name


# --- the protocol ----------------------------------------------------------------------------------


def test_without_the_option_both_get_their_first_question_at_the_same_step():
    a, b = HEAD_ON["agents"]
    _, record, _ = session_on(HEAD_ON, "silent", {a: DANCE_A, b: DANCE_B}, settings=STAGGER, core=V9, first_asked=a, reask_first=b)
    one, two = firsts(record)
    assert one["step"] == two["step"]


@pytest.mark.parametrize("who", [0, 1])
def test_with_the_option_one_is_asked_first_and_the_other_a_second_later(who):
    a, b = HEAD_ON["agents"]
    first = (a, b)[who]
    _, record, _ = session_on(HEAD_ON, "silent", {a: DANCE_A, b: DANCE_B}, settings=ONE_FIRST, core=V9, first_asked=a, reask_first=first)
    assert record["protocol"]["first_ask_one_at_a_time"] is True
    one, two = firsts(record)
    assert one["agent_id"] == first and "deferred_s" not in one
    assert two["time_s"] - one["time_s"] == pytest.approx(1.0) and two["deferred_s"] == pytest.approx(1.0)
    assert two["trigger_reasons"]


def test_with_the_option_nobody_is_ever_asked_at_the_same_step_as_another():
    a, b = HEAD_ON["agents"]
    _, record, _ = session_on(HEAD_ON, "silent", {a: DANCE_A, b: DANCE_B}, settings=ONE_FIRST, core=V9, first_asked=a, reask_first=a)
    steps = [p["step"] for p in record["decision_points"]]
    assert len(steps) == len(set(steps)) and len(steps) > 2


# --- the experiment layer --------------------------------------------------------------------------


def test_rf74_is_rf73_with_only_the_two_options_the_name_and_the_cap_changed():
    rf73, rf74 = load_yaml(resolve_path(RF73)), load_yaml(resolve_path(RF74))
    assert rf74["experiment_name"] == "rf74_round2_passage_make_way_one_first"
    assert rf74["protocol"] == {**rf73["protocol"], "reask_one_at_a_time": True, "reask_delay_s": 1.0, "first_ask_one_at_a_time": True}
    for key in set(rf73) | set(rf74):
        if key in ("experiment_name", "description", "protocol", "budget"):
            continue
        assert rf73.get(key) == rf74.get(key), key
    assert {k: v for k, v in rf74["budget"].items() if k != "cap_usd"} == {k: v for k, v in rf73["budget"].items() if k != "cap_usd"}
    config = E.ResolutionConfig.load(resolve_path(RF74))
    assert config.protocol.first_ask_one_at_a_time and config.protocol.reask_one_at_a_time


def test_the_cap_matches_claude_md():
    recorded = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    cap = load_yaml(resolve_path(RF74))["budget"]["cap_usd"]
    if "**Approved for issue #200 only" not in recorded:
        assert cap == 0.0  # no paid call before the approval is recorded
    else:
        assert "rf74_round2_passage_make_way_one_first" in recorded


def test_claude_md_records_the_asking_decision():
    recorded = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    assert "first_ask_one_at_a_time: true" in recorded and "ask one person first" in recorded
