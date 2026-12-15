"""Round 3 (issue #77, RF-21): someone behind says "excuse me". The corridor overtaking scenario, the
overtaking plug-in and its they_have_moved_aside event, footsteps (llm_view_v3, resolve_v13) and the
headphones design factor, and the screening config."""

from __future__ import annotations

import copy
import json
import math
from dataclasses import replace

import pytest

from negsim.configutil import PACKAGE_ROOT, ConfigError, load_yaml, resolve_path
from negsim.experiment.avoidance import simulation_for
from negsim.llm.mock import MockClient
from negsim.resolution import execute as X
from negsim.resolution import experiment as E
from negsim.resolution import protocol as P
from negsim.resolution import scenarios as S
from negsim.resolution.outcomes import physical_outcome
from negsim.resolution.design import ALL_FACTORS, FACTOR_LEVELS, HEADPHONES
from negsim.resolution.perceive import Body, Exchange, LLMViewSettings, footsteps_heard
from negsim.resolution.prompt import CoreTemplate
from negsim.resolution.scenario import EventContext
from negsim.rulegen.replay import source_plan
from negsim.scenarios.registry import build_crowd_scenario
from test_encounter_protocol import LLM, STORE, policy, reply

CASE = STORE.get("overtake_4d03a367", 1)  # 1.4 m (overtake_30b75d35 was the 1.2 m version)
CONFIG = PACKAGE_ROOT / "configs" / "resolution" / "rf21_round3_overtaking_screening.yaml"
V2 = LLMViewSettings.load(resolve_path("configs/resolution/llm_view_v2.yaml"))
V3 = LLMViewSettings.load(resolve_path("configs/resolution/llm_view_v3.yaml"))
V13, V12 = CoreTemplate.load("resolve_v13"), CoreTemplate.load("resolve_v12")
WALK_ON = reply("Keep walking.", [{"speed_mps": 1.4, "until": "other_passes"}])
SETTINGS = P.ProtocolSettings.from_mapping(
    {"max_decision_points": 6, "min_gap_s": 1.0, "no_conflict_end_s": 1.0, "max_prompted": 4, "speech_words_per_second": 2.5,
     "execution": "keep_line_replan", "exchange": "turn_taking", "always_heard": False, "no_conflict_waits_for_plans": True},
    "test",
)


def walker(agent, x, y=0.0, speed=1.1):
    return Body(agent, (x, y), (speed, 0.0), facing_rad=0.0, radius_m=0.25)


def run(condition, view=V3, core=V13, headphones=(), answers=None):
    sim = simulation_for(source_plan(CASE))
    session = P.EncounterSession(
        sim, CASE["agents"], S.load_scenario("overtaking"), condition, MockClient(policy=policy(answers or {})), LLM,
        SETTINGS, view, core,
    )
    session.exchange.headphones = frozenset(headphones)
    session.run_session()
    return session, session.as_dict()


def first_point(record, agent):
    return next((p for p in record["decision_points"] if p["agent_id"] == agent), None)


# --- settings and templates -----------------------------------------------------------------------


def test_llm_view_v2_is_described_as_before_and_v3_adds_only_the_two_placeholders():
    assert "footsteps_range_m" not in V2.as_dict() and "headphones_hearing_m" not in V2.as_dict()
    assert V3.as_dict() == {**V2.as_dict(), "footsteps_range_m": 2.0, "headphones_hearing_m": 1.0}


def test_resolve_v13_is_resolve_v12_plus_the_footsteps_line():
    assert V13.hears_footsteps and not V12.hears_footsteps
    extra = {k: v for k, v in V13.data["view"].items() if k not in V12.data["view"]}
    assert extra == {"footsteps_heard": "- You hear footsteps {direction}, {band}."}
    assert {k: v for k, v in V13.data["view"].items() if k in V12.data["view"]} == V12.data["view"]
    assert {k: v for k, v in V13.data.items() if k not in ("view", "version", "provenance")} == \
        {k: v for k, v in V12.data.items() if k not in ("view", "version", "provenance")}


@pytest.mark.parametrize("value", [0.0, -1.0, True, "2"])
def test_a_footsteps_range_must_be_a_positive_distance(value):
    with pytest.raises(ConfigError):
        replace(V2, footsteps_range_m=value)


# --- footsteps and headphones ---------------------------------------------------------------------


def test_footsteps_are_heard_within_the_range_and_never_beyond():
    listener = walker(1, 0.0)
    assert footsteps_heard(listener, walker(0, -1.9, speed=1.48), V3, V3.hearing_range_m) == ("behind", "far")
    assert footsteps_heard(listener, walker(0, -0.9, speed=1.48), V3, V3.hearing_range_m) == ("behind", "close")
    assert footsteps_heard(listener, walker(0, -2.1, speed=1.48), V3, V3.hearing_range_m) is None
    assert footsteps_heard(listener, walker(0, -1.0, speed=0.0), V3, V3.hearing_range_m) is None  # standing: no steps
    assert footsteps_heard(listener, walker(0, -1.0, speed=1.48), V2, V2.hearing_range_m) is None  # off under v2


def test_headphones_cut_footsteps_and_speech_to_their_range():
    listener, behind = walker(1, 0.0), walker(0, -1.5, speed=1.48)
    assert footsteps_heard(listener, behind, V3, V3.hearing_of(True)) is None
    assert footsteps_heard(listener, walker(0, -0.9, speed=1.48), V3, V3.hearing_of(True)) is not None
    exchange = Exchange(V3)
    exchange.headphones = frozenset({1})
    assert exchange.hearing_m(1) == 1.0 and exchange.hearing_m(0) == V3.hearing_range_m
    assert exchange.say(0.0, 0, "Excuse me.", [behind, listener]).heard_by == {}
    exchange.headphones = frozenset()
    assert set(exchange.say(0.0, 0, "Excuse me.", [behind, listener]).heard_by) == {1}


def test_without_footsteps_the_one_in_front_is_never_asked_in_silent():
    _, record = run("silent", view=V2, core=V12, answers={0: WALK_ON})
    assert first_point(record, 0) is not None and first_point(record, 1) is None


def test_with_footsteps_the_one_in_front_is_asked_when_they_come_within_2_m_and_told_of_them():
    _, record = run("silent", answers={0: WALK_ON})
    point = first_point(record, 1)
    assert point is not None
    assert point["view"]["footsteps"] == {"direction": "behind", "band": "far"}
    assert "- You hear footsteps behind you, further away." in point["prompt"]["messages"][-1]["content"]
    # 4.0 m apart at the start, closing at about 0.3 m/s: within 2.0 m after about 6.7 s, not before.
    assert 6.0 <= point["time_s"] <= 7.5 and point["trigger_reasons"] == ["trigger", "perceives:0"]


def test_with_headphones_the_one_in_front_is_asked_only_within_1_m():
    _, plain = run("silent", answers={0: WALK_ON})
    _, muffled = run("silent", headphones=(1,), answers={0: WALK_ON})
    first, later = first_point(plain, 1), first_point(muffled, 1)
    assert later["time_s"] > first["time_s"] + 2.0  # within 1.0 m instead of 2.0 m
    assert later["view"]["footsteps"] == {"direction": "behind", "band": "close"}


# --- the plug-in -----------------------------------------------------------------------------------


def test_they_have_moved_aside_reads_the_room_beside_the_partner():
    sim = simulation_for(source_plan(CASE))
    plugin = S.load_scenario("overtaking")
    front = sim.world.agents[1]
    context = EventContext(sim, 0, 1, 0.0, {})
    assert not plugin.happened("they_have_moved_aside", context)  # 1.4 m corridor: 0.45 m free either side
    front.pose = replace(front.pose, y=0.2)  # 0.65 m free on one side: enough for a 0.5 m body and its 0.1 m margin
    assert plugin.happened("they_have_moved_aside", context)
    front.pose = replace(front.pose, y=0.1)  # 0.55 m: not enough
    assert not plugin.happened("they_have_moved_aside", context)


# A sidestep step ends once that far aside, whatever its until says; the plain step after it keeps the new line
# (keep_line_replan) until the other has passed.
FOLLOW = [{"speed_mps": 1.48, "until": {"at_distance_m": 1.5}}, {"speed_mps": 1.1, "until": "they_have_moved_aside"},
          {"sidestep": {"to": "right", "metres": 0.4}, "speed_mps": 1.1, "until": "other_passes"},
          {"speed_mps": 1.48, "until": "other_passes"}]
STEP_LEFT = [{"sidestep": {"to": "left", "metres": 0.4}, "speed_mps": 1.1, "until": "other_passes"},
             {"speed_mps": 1.1, "until": "other_passes"}]
EVENTS = ("other_passes", "other_stops", "they_have_moved_aside")


def replayed(follower, front=None, front_at_s=6.6):
    """The case run in plan_only under round 3's execution: the follower's plan from the start, the front's
    at ``front_at_s`` (the follower then about 1.5 m behind, as when the front hears the footsteps)."""
    plugin = S.load_scenario("overtaking")
    sim = simulation_for(source_plan(CASE))
    run_ = X.PlanRun(sim, X.MODE_PLAN_ONLY, plugin, CASE["agents"], X.EXECUTION_KEEP_LINE_REPLAN)
    run_.advance({0: X.steps_from_dicts(follower, 2.0, EVENTS)}, front_at_s)
    run_.advance({1: X.steps_from_dicts(front, 2.0, EVENTS)} if front is not None else {}, math.inf)
    result = run_.finish()
    return physical_outcome(sim, result, run_.driver.track, CASE["agents"], run_.driver.started_step, plugin, result.goal_times)


def test_the_follower_waits_until_they_have_moved_aside_then_gets_past():
    row = replayed(FOLLOW, STEP_LEFT)
    assert row["behind"] == 0 and row["got_past"] and row["got_past_s"] is not None
    assert row["aside_side_1"] == "left" and row["aside_side_0"] == "right" and row["max_aside_m_1"] >= 0.3
    # At 1.4 m, both 0.4 m over leave 0.3 m between them: no near miss, so resolved.
    assert row["resolved"] and not (row["collision"] or row["near_miss"] or row["deadlock"])


def test_a_follower_who_never_sees_them_move_aside_never_gets_past_and_is_not_resolved():
    row = replayed(FOLLOW)
    assert not row["got_past"] and row["got_past_s"] is None and not row["resolved"]
    assert row["aside_side_1"] is None


def test_following_at_the_same_pace_does_not_end_the_encounter_as_passed():
    follow = reply("Follow them.", [{"speed_mps": 1.1, "until": "they_have_moved_aside"}])
    _, record = run("silent", answers={0: follow})
    assert record["encounter"]["end"]["time_s"] > 10.0  # before issue #77's change: passed after 0.1 s


def test_for_the_one_in_front_the_other_has_passed_only_once_clear_ahead():
    sim = simulation_for(source_plan(CASE))
    plugin = S.load_scenario("overtaking")
    behind, front = sim.world.agents[0], sim.world.agents[1]
    context = EventContext(sim, 1, 0, 0.0, {})  # the front's step, its partner the one behind
    assert not plugin.happened("other_passes", context)
    # Drifting apart sideways, the one behind still behind: not passed (the passing plug-in said it was).
    front.pose, front.velocity = replace(front.pose, y=0.4), (1.1, 0.3)
    behind.pose, behind.velocity = replace(behind.pose, x=front.pose.x - 1.0, y=-0.4), (1.48, -0.3)
    assert not plugin.happened("other_passes", context)
    # Level, centres crossed: not yet clear.
    behind.pose = replace(behind.pose, x=front.pose.x + 0.3)
    assert not plugin.happened("other_passes", context)
    # Clear ahead by more than the two radii and the margin, and pulling away: passed.
    behind.pose = replace(behind.pose, x=front.pose.x + 0.7)
    assert plugin.happened("other_passes", context)


def test_the_one_ahead_is_the_one_further_along_the_way():
    assert E.ahead_of(simulation_for(source_plan(CASE)), (0, 1)) == 1


def test_the_corridor_refuses_a_slower_walker_behind_and_a_start_in_a_wall():
    raw = load_yaml(resolve_path("configs/scenarios/corridor_overtaking_v2.yaml"))
    assert build_crowd_scenario(raw).agents[0].preferred_speed == 1.48
    slow = copy.deepcopy(raw)
    overrides = slow["agents"]["overrides"]
    overrides[0]["preferred_speed"], overrides[1]["preferred_speed"] = overrides[1]["preferred_speed"], overrides[0]["preferred_speed"]
    with pytest.raises(ConfigError, match="faster"):
        build_crowd_scenario(slow)
    wall = copy.deepcopy(raw)
    wall["geometry"]["lateral_offsets"] = [0.0, 0.5]  # 0.5 + 0.25 > 0.7
    with pytest.raises(ConfigError, match="wall"):
        build_crowd_scenario(wall)


# --- the design and the config ---------------------------------------------------------------------


def test_headphones_is_the_last_factor_so_earlier_cells_keep_their_ids():
    assert ALL_FACTORS[-1] == HEADPHONES and FACTOR_LEVELS[HEADPHONES] == ("neither", "ahead")


def test_footsteps_need_a_template_with_wording_and_headphones_need_a_range(tmp_path):
    raw = load_yaml(CONFIG)
    raw["templates"] = {**raw["templates"], "core": "resolve_v12"}
    path = tmp_path / "c.yaml"
    path.write_text(json.dumps(raw), encoding="utf-8")
    with pytest.raises(ConfigError, match="footsteps"):
        E.plan(E.ResolutionConfig.load(path))
    raw = load_yaml(CONFIG)
    raw["llm_view"] = "configs/resolution/llm_view_v2.yaml"
    path.write_text(json.dumps(raw), encoding="utf-8")
    with pytest.raises(ConfigError, match="headphones"):
        E.plan(E.ResolutionConfig.load(path))


def test_the_cap_matches_claude_md():
    text = (PACKAGE_ROOT.parent / "CLAUDE.md").read_text(encoding="utf-8")
    assert "**Approved for issue #77 only, 2026-12-13:**" in text and "a cap of **USD 0.50**" in text
    assert E.ResolutionConfig.load(CONFIG).budget["cap_usd"] == 0.50


def test_the_screening_plans_192_sessions_in_three_conditions():
    config = E.ResolutionConfig.load(CONFIG)
    sessions = E.plan(config).sessions
    assert len(sessions) == 192 and {s.condition for s in sessions} == {"silent", "non_verbal", "talk"}
    assert {s.cell[HEADPHONES] for s in sessions} == {"neither", "ahead"}
    assert config.protocol.always_heard is False
