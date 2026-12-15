"""Issue #201 (RF-75): round 3 with a free choice of how to ask. Sounds (clear_throat, cough), heard as far as
speech and cut by headphones as speech is, and a touch (tap_shoulder), felt within llm_view.touch_reach_m whatever
the headphones; only a core template that lists them (resolve_v15) lets a reply make them; the config."""

from __future__ import annotations

import json
from dataclasses import replace

import pytest

from negsim.configutil import PACKAGE_ROOT, ConfigError, load_yaml, resolve_path
from negsim.resolution import experiment as E
from negsim.resolution.mock import POLICIES
from negsim.negotiation.parsing import TurnParseError
from negsim.resolution.perceive import Exchange, LLMViewSettings
from negsim.resolution.prompt import CoreTemplate
from negsim.resolution.reply import ReplyContext, parse_reply
from negsim.resolution.view import ALL_SIGNALS, SIGNALS, SOUND_SIGNALS, TOUCH_SIGNALS, Sensed, View
from test_rf21_overtaking import CONFIG as RF21, V3, V13, first_point, reply, run, walker

CONFIG = PACKAGE_ROOT / "configs" / "resolution" / "rf75_round3_overtaking_free_choice.yaml"
V4 = LLMViewSettings.load(resolve_path("configs/resolution/llm_view_v4.yaml"))
V15 = CoreTemplate.load("resolve_v15")


def every_2_s(signal):
    """The one behind walks on for 2 s and makes ``signal``, so is asked again every 2 s or so."""
    return reply("Get their attention.", [{"speed_mps": 1.48, "until": {"seconds": 2}}], signal=signal)


# --- settings and templates -----------------------------------------------------------------------


def test_llm_view_v4_is_v3_plus_only_the_touch_reach_and_v3_is_described_as_before():
    assert "touch_reach_m" not in V3.as_dict()
    assert V4.as_dict() == {**V3.as_dict(), "touch_reach_m": 0.5}


@pytest.mark.parametrize("value", [0.0, -0.5, True, "0.5"])
def test_a_touch_reach_must_be_a_positive_distance(value):
    with pytest.raises(ConfigError):
        replace(V3, touch_reach_m=value)


def test_earlier_templates_keep_the_gestures_and_resolve_v15_adds_two_sounds_and_a_touch():
    assert V13.signals == SIGNALS == CoreTemplate.load("resolve_v9").signals
    assert V15.signals == (*SIGNALS, *SOUND_SIGNALS, *TOUCH_SIGNALS) == ALL_SIGNALS


def test_resolve_v15_is_resolve_v13_plus_the_signals_and_their_wording():
    new_view = {k: v for k, v in V15.data["view"].items() if k not in V13.data["view"]}
    assert set(new_view) == {"sounds_heard", "sound_heard_seen", "sound_heard_unseen", "felt_header", "touch_felt_seen", "touch_felt_unseen"}
    made = V15.data["view"]["signals_made"]
    assert {k: v for k, v in made.items() if k in V13.data["view"]["signals_made"]} == V13.data["view"]["signals_made"]
    assert set(made) - set(V13.data["view"]["signals_made"]) == {"clear_throat", "cough", "tap_shoulder"}
    same = {k: v for k, v in V15.data["view"].items() if k in V13.data["view"] and k != "signals_made"}
    assert same == {k: v for k, v in V13.data["view"].items() if k != "signals_made"}
    for condition in ("silent", "independent"):  # no signalling there: word for word
        assert V15.data["conditions"][condition] == V13.data["conditions"][condition]
    for condition in ("non_verbal", "talk"):
        text = V15.system(condition, run.__globals__["S"].load_scenario("overtaking"))
        assert '"clear_throat" or "cough"' in text and '"tap_shoulder"' in text and "Nobody hears a signal." not in text


def test_a_template_that_lists_a_new_signal_needs_its_wording():
    data = json.loads(json.dumps(V15.data))
    del data["view"]["felt_header"]
    with pytest.raises(ConfigError, match="felt_header"):
        CoreTemplate("t", data, "x")
    data = json.loads(json.dumps(V13.data))
    data["signals"] = [*SIGNALS, "cough"]
    with pytest.raises(ConfigError, match="sounds_heard"):
        CoreTemplate("t", data, "x")
    data["signals"] = [*SIGNALS, "whistle"]
    with pytest.raises(ConfigError, match="signals lists"):
        CoreTemplate("t", data, "x")


# --- the reply ------------------------------------------------------------------------------------


@pytest.mark.parametrize("signal", ["clear_throat", "cough", "tap_shoulder"])
def test_only_a_template_that_lists_them_lets_a_reply_make_the_new_signals(signal):
    raw = reply("Get their attention.", [], signal=signal, message="")
    old = ReplyContext("talk", 2.0, ("other_passes",))
    with pytest.raises(TurnParseError, match="unknown_signal"):
        parse_reply(raw, old)
    assert parse_reply(raw, replace(old, signals=V15.signals)).signal == signal


# --- perceiving them --------------------------------------------------------------------------------


def test_a_sound_is_heard_as_far_as_speech_from_any_direction_and_never_seen():
    exchange, front = Exchange(V4), walker(1, 0.0)
    near = exchange.signal(0.0, 0, "clear_throat", [walker(0, -3.0), front], [])
    assert near.heard_by == {1: ("behind", "far")} and near.seen_by == frozenset() and near.felt_by == {}
    assert near.reaches(1) and not near.reaches(2)
    assert exchange.signal(0.0, 0, "cough", [walker(0, -3.3), front], []).heard_by == {}  # beyond 3.2 m


def test_headphones_cut_a_sound_as_they_cut_speech_but_not_a_tap():
    exchange, front = Exchange(V4), walker(1, 0.0)
    exchange.headphones = frozenset({1})
    assert exchange.signal(0.0, 0, "clear_throat", [walker(0, -1.5), front], []).heard_by == {}
    assert exchange.signal(0.0, 0, "clear_throat", [walker(0, -0.9), front], []).heard_by == {1: ("behind", "close")}
    assert exchange.signal(0.0, 0, "tap_shoulder", [walker(0, -0.9), front], []).felt_by == {1: ("behind", "close")}


def test_a_tap_is_felt_only_within_reach_body_edge_to_body_edge():
    exchange, front = Exchange(V4), walker(1, 0.0)
    # Bodies of radius 0.25: 0.5 m of reach is 1.0 m centre to centre.
    assert set(exchange.signal(0.0, 0, "tap_shoulder", [walker(0, -1.0), front], []).felt_by) == {1}
    assert exchange.signal(0.0, 0, "tap_shoulder", [walker(0, -1.1), front], []).felt_by == {}
    assert Exchange(V3).signal(0.0, 0, "tap_shoulder", [walker(0, -0.6), front], []).felt_by == {}  # no reach set


def test_a_gesture_is_seen_as_before_and_heard_by_nobody():
    made = Exchange(V4).signal(0.0, 0, "wave_on", [walker(0, 3.0, speed=-1.0), replace(walker(1, 0.0))], [])
    assert made.heard_by == {} and made.felt_by == {}


def test_a_view_records_what_was_sensed_only_when_there_is_something():
    view = View(1, 1, None, (), {"core": {}, "scenario": {}})
    assert "sensed" not in view.as_dict()
    sensed = replace(view, sensed=(Sensed("cough", "heard", None, "behind", "far"),))
    assert list(sensed.as_dict()["sensed"]) == [{"signal": "cough", "sense": "heard", "label": None, "direction": "behind", "band": "far"}]
    with pytest.raises(ValueError):
        Sensed("tap_shoulder", "heard")
    with pytest.raises(ValueError):
        Sensed("wave_on", "heard")


# --- in a session -----------------------------------------------------------------------------------


def test_the_one_in_front_is_asked_when_they_hear_the_other_clear_their_throat_and_told_of_it():
    _, record = run("talk", view=V4, core=V15, answers={0: every_2_s("clear_throat")})
    point = first_point(record, 1)
    heard = next(s for s in record["signals"] if s["heard_by"])
    assert heard["signal"] == "clear_throat" and "seen_by" in heard and "felt_by" not in heard
    # Heard at about 4.2 s, 3.2 m or less behind; before the footsteps (2.0 m, about 5.3 s).
    assert point["time_s"] < 5.0 and point["trigger_reasons"] == ["trigger", "perceives:0"]
    text = point["prompt"]["messages"][-1]["content"]
    assert "- You hear someone behind you, further away, clear their throat." in text
    later = [p for p in record["decision_points"] if p["agent_id"] == 1][1:]
    assert later and all("signalled:0" in p["trigger_reasons"] for p in later)


def test_the_one_in_front_feels_a_tap_only_once_the_other_is_within_reach():
    _, record = run("talk", view=V4, core=V15, answers={0: every_2_s("tap_shoulder")})
    felt = [s for s in record["signals"] if s["felt_by"]]
    assert felt and all(s["time_s"] > 8.0 for s in felt) and len(felt) < len(record["signals"])
    point = next(p for p in record["decision_points"] if p["agent_id"] == 1 and "WHAT YOU FEEL" in p["prompt"]["messages"][-1]["content"])
    assert "WHAT YOU FEEL\n- Someone behind you taps you on the shoulder." in point["prompt"]["messages"][-1]["content"]
    assert list(point["view"]["sensed"]) == [{"signal": "tap_shoulder", "sense": "felt", "label": None, "direction": "behind", "band": "close"}]


def test_round_3_sessions_under_resolve_v13_are_recorded_as_before():
    _, record = run("talk", answers={0: reply("Ask.", [], message="Excuse me.", signal="none")})
    assert all("heard_by" not in s and "felt_by" not in s for s in record["signals"])
    assert all("sensed" not in p["view"] for p in record["decision_points"])


# --- the config -------------------------------------------------------------------------------------


def test_rf75_is_rf21_with_one_free_condition_8_repeats_one_person_first_and_the_new_signals():
    mine, base = load_yaml(CONFIG), load_yaml(RF21)
    assert mine["conditions"] == ["talk"] and mine["design"]["repeats"] == 8
    assert {k: v for k, v in mine["design"].items() if k != "repeats"} == {k: v for k, v in base["design"].items() if k != "repeats"}
    assert mine["protocol"] == {**base["protocol"], "reask_one_at_a_time": True, "reask_delay_s": 1.0, "first_ask_one_at_a_time": True}
    assert mine["templates"] == {**base["templates"], "core": "resolve_v15"}
    assert mine["llm_view"] == "configs/resolution/llm_view_v4.yaml"
    assert mine["llm"] == {**base["llm"], "mock_policy": "resolution_free_signal_rehearsal_v1"}
    assert mine["scenarios"] == base["scenarios"] and mine["resolution_gate"]["plan_only_resolved_min"] == 0.50
    assert "resolution_free_signal_rehearsal_v1" in POLICIES


def test_rf75_plans_128_talk_sessions_and_is_not_approved_for_a_paid_run():
    config = E.ResolutionConfig.load(CONFIG)
    sessions = E.plan(config).sessions
    assert len(sessions) == 128 and {s.condition for s in sessions} == {"talk"}
    assert config.protocol.first_ask_one_at_a_time and config.protocol.reask_one_at_a_time
    text = (PACKAGE_ROOT.parent / "CLAUDE.md").read_text(encoding="utf-8")
    if "**Approved for issue #201 only" not in text:
        assert config.budget["cap_usd"] == 0.0
