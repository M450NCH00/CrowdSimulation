"""Issue #199 (RF-73): a fixed make-way step at the narrow passage (``resolve_v14``).

Under ``resolve_v14`` a step may be ``{"make_way": "left"}`` or ``"right"``. The reply parser expands it, for the agent
where it is, into steps the executor already carries out: walk backwards out of the narrow stretch if needed, sidestep
as far as the wall allows, stand still until the other has passed (``negsim.resolution.make_way``). Every earlier
template reads such a step as before (unreadable: it has no ``until``), and every earlier config behaves as before.
"""

from __future__ import annotations

import json
from dataclasses import replace

import pytest

from negsim.configutil import PACKAGE_ROOT, REPO_ROOT, load_yaml, resolve_path
from negsim.negotiation.parsing import TurnParseError
from negsim.resolution import experiment as E
from negsim.resolution import make_way as M
from negsim.resolution.execute import steps_from_dicts
from negsim.resolution.mock import MAKE_WAY_PATHS, POLICIES, RESOLVE_PATHS
from negsim.resolution.prompt import CoreTemplate
from negsim.resolution.reply import ReplyContext, parse_reply
from negsim.experiment.avoidance import simulation_for
from test_encounter_protocol import STORE, session_on, source_plan

RF19 = "configs/resolution/round2_passage_screening.yaml"
RF70 = "configs/resolution/rf70_round2_passage_standoff.yaml"
ENDS = "configs/resolution/rf73_round2_passage_make_way.yaml"
INSIDE = "configs/resolution/rf73_round2_passage_inside_make_way.yaml"
V12, V14 = CoreTemplate.load("resolve_v12"), CoreTemplate.load("resolve_v14")
PROTOCOL = E.ResolutionConfig.load(RF70).protocol  # silent, turn-taking, keep_line_replan, the stand-off re-ask
EVENTS = ("other_passes", "other_stops", "i_am_out_of_the_stretch")


def answer(*steps):
    return json.dumps({"intent": "x", "steps": list(steps), "reason": "r"})


def context(place=None):
    return ReplyContext("silent", 2.0, EVENTS, 3.0, True, True, True, True, make_way=place)


INSIDE_PLACE = M.MakeWayPlace(back_up_m=2.15, room_left_m=0.875, room_right_m=0.875, radius_m=0.25, usual_speed_mps=1.3)


# --- the template ----------------------------------------------------------------------------------


def test_resolve_v14_is_resolve_v12_plus_the_make_way_line():
    assert V14.make_way and not V12.make_way
    v12, v13 = V12.data, V14.data
    assert {k for k in v13 if v13[k] != v12.get(k)} == {"version", "provenance", "make_way", "step_format"}
    added = [line for line in v13["step_format"].splitlines() if line not in v12["step_format"].splitlines()]
    assert len(added) == 2 and added[0].startswith('"make_way": "left" or "right"')
    assert added[1].endswith("except a step that walks backwards, sidesteps or makes way.")


def test_no_earlier_core_template_has_the_flag():
    manifest = json.loads((PACKAGE_ROOT / "negsim" / "negotiation" / "templates" / "MANIFEST.json").read_text(encoding="utf-8"))
    earlier = [key for key in manifest["templates"] if key.startswith("resolve_v") and key != "resolve_v14"]
    assert "resolve_v12" in earlier
    for key in earlier:
        assert not CoreTemplate.load(key).make_way, key


# --- the parser ------------------------------------------------------------------------------------


def test_without_the_flag_a_make_way_step_reads_as_before():
    with pytest.raises(TurnParseError):
        parse_reply(answer({"make_way": "left"}), context())


def test_inside_the_stretch_it_backs_out_stands_aside_and_waits():
    reply = parse_reply(answer({"make_way": "right"}), context(INSIDE_PLACE))
    assert [step.as_dict() for step in reply.steps] == [
        {"back_up_m": 2.15},
        {"speed_mps": 1.3, "turn": {"to": "right", "degrees": 75.0}, "sidestep": {"to": "right", "metres": 0.57}},
        {"speed_mps": 0.0, "until": "other_passes"},
    ]
    assert reply.flags == ("make_way:right",)


def test_far_enough_before_the_stretch_it_does_not_back_up():
    place = replace(INSIDE_PLACE, back_up_m=0.0)
    reply = parse_reply(answer({"make_way": "left"}), context(place))
    assert [step.back_up_m for step in reply.steps] == [None, None] and reply.steps[0].sidestep.to == "left"


def test_other_keys_are_ignored_and_flagged_and_a_bad_side_is_unreadable():
    reply = parse_reply(answer({"make_way": "left", "speed_mps": 0.5}), context(INSIDE_PLACE))
    assert "make_way_key_ignored:steps[0].speed_mps" in reply.flags and len(reply.steps) == 3
    with pytest.raises(TurnParseError, match="unknown_make_way_side"):
        parse_reply(answer({"make_way": "back"}), context(INSIDE_PLACE))


def test_it_may_follow_other_steps():
    reply = parse_reply(answer({"speed_mps": 1.0, "until": {"seconds": 1}}, {"make_way": "left"}), context(INSIDE_PLACE))
    assert len(reply.steps) == 4 and reply.steps[1].back_up_m == 2.15


def test_with_no_room_it_only_waits_and_with_no_wall_it_steps_a_fixed_amount():
    cramped = replace(INSIDE_PLACE, room_left_m=0.28)
    reply = parse_reply(answer({"make_way": "left"}), context(cramped))
    assert "no_room:left" in reply.flags and [s.sidestep for s in reply.steps] == [None, None]
    open_side = replace(INSIDE_PLACE, room_right_m=None)
    assert parse_reply(answer({"make_way": "right"}), context(open_side)).steps[1].sidestep.metres == M.NO_WALL_SIDESTEP_M


def test_the_expanded_steps_read_back_as_recorded_steps():
    reply = parse_reply(answer({"make_way": "right"}), context(INSIDE_PLACE))
    back = steps_from_dicts([step.as_dict() for step in reply.steps], 2.0, EVENTS)
    assert back == reply.steps


# --- where the agent is ----------------------------------------------------------------------------


class Rect:
    def __init__(self, xmin, ymin, xmax, ymax):
        self.xmin, self.ymin, self.xmax, self.ymax = xmin, ymin, xmax, ymax


STRETCH = [Rect(-2.0, -0.4, 2.0, 0.4)]


def test_the_entrance_is_measured_on_the_stretch_itself():
    assert M._entrance((-0.4, 0.0), 0.0, STRETCH) == pytest.approx(1.6)  # 1.6 m in, walking +x
    assert M._entrance((0.4, 0.0), 3.141592653589793, STRETCH) == pytest.approx(1.6)  # the same from the other end
    assert M._entrance((4.0, 0.0), 3.141592653589793, STRETCH) == pytest.approx(-2.0)  # 2 m before it
    assert M._entrance((3.0, 0.0), 0.0, STRETCH) is None  # already through it
    assert M._entrance((0.0, 1.2), 0.0, STRETCH) is None  # beside it


def test_the_place_on_both_round_2_layouts():
    """At the start: 1.6 m inside the stretch (RF-19's layout) backs out 1.6 + 0.25 + 0.30 m; 2 m before it (RF-68's)
    does not back up. From there the corridor's walls are 0.875 m away on each side."""
    for key, back in {"passage_03a2a59a": 2.15, "bottleneck_717becf7": 0.0}.items():
        case = STORE.get(key, 1)
        sim = simulation_for(source_plan(case))
        for agent in case["agents"]:
            place = M.place_of(sim, agent)
            assert place.back_up_m == pytest.approx(back, abs=0.01), (key, agent)
            assert place.room_left_m == pytest.approx(0.875) and place.room_right_m == pytest.approx(0.875)


# --- in the simulator ------------------------------------------------------------------------------

WALK = answer({"speed_mps": 1.3, "until": "i_am_out_of_the_stretch"})


def test_from_the_ends_making_way_to_the_right_lets_the_other_through():
    case = STORE.get("bottleneck_717becf7", 1)
    a, b = case["agents"]
    run, record, _ = session_on(case, "silent", {b: answer({"make_way": "right"}), a: WALK}, settings=PROTOCOL, core=V14, first_asked=a)
    assert record["encounter"]["end"]["reason"] == "passed"
    made = [p for p in record["decision_points"] if p["agent_id"] == b][0]
    assert "make_way:right" in made["parsed"]["flags"] and made["plan_given"][-1] == {"speed_mps": 0.0, "until": "other_passes"}
    assert run.sim.world.agents[b].pose.y == pytest.approx(0.57, abs=0.01)  # flat to the wall, 0.05 m off it


def test_from_the_ends_making_way_into_the_walkers_line_collides():
    """A property of the scenario, not of the step: after the stretch each path bears towards the walker's own right,
    which is the left of the one facing it. Without a step of its own, the walker walks into whoever stands there."""
    case = STORE.get("bottleneck_717becf7", 1)
    a, b = case["agents"]
    _, record, _ = session_on(case, "silent", {b: answer({"make_way": "left"}), a: WALK}, settings=PROTOCOL, core=V14, first_asked=a)
    assert record["encounter"]["end"]["reason"] == "collision"


def test_inside_the_stretch_it_backs_out_when_the_other_waits():
    case = STORE.get("passage_03a2a59a", 1)
    a, b = case["agents"]
    hold = answer({"speed_mps": 0.0, "until": "other_stops"}, {"speed_mps": 1.3, "until": "i_am_out_of_the_stretch"})
    run, record, _ = session_on(case, "silent", {a: answer({"make_way": "left"}), b: hold}, settings=PROTOCOL, core=V14, first_asked=a)
    made = [p for p in record["decision_points"] if p["agent_id"] == a][0]
    assert made["plan_given"][0] == {"back_up_m": 2.15}
    assert record["encounter"]["end"]["reason"] == "passed"
    assert run.sim.world.agents[a].pose.x < -2.0 - 0.25  # out of the stretch


def test_resolve_v12_prompts_and_plans_are_unchanged():
    case = STORE.get("bottleneck_717becf7", 1)
    a, b = case["agents"]
    stay = answer({"speed_mps": 0.0, "until": "other_passes"})
    _, record, client = session_on(case, "silent", {a: WALK, b: stay}, settings=PROTOCOL, core=V12, first_asked=a)
    assert all('"make_way"' not in r.messages[0]["content"] for r in client.requests)
    assert not any("make_way" in json.dumps(p["parsed"]) for p in record["decision_points"])


# --- the mock policy -------------------------------------------------------------------------------


def test_the_mock_policy_keeps_the_old_paths_and_adds_the_new_ones():
    assert list(MAKE_WAY_PATHS)[: len(RESOLVE_PATHS)] == list(RESOLVE_PATHS)
    assert {"make_way_left", "make_way_right", "make_way_extra_key", "walk_then_make_way", "make_way_bad_side"} <= set(MAKE_WAY_PATHS)
    assert "resolution_make_way_rehearsal_v1" in POLICIES and "resolution_rehearsal_v1" in POLICIES


# --- the configs -----------------------------------------------------------------------------------


@pytest.mark.parametrize("new, old, also", [(ENDS, RF70, set()), (INSIDE, RF19, {"standoff_reask_s"})])
def test_each_config_is_its_baseline_with_resolve_v14(new, old, also):
    n, o = E.ResolutionConfig.load(new), E.ResolutionConfig.load(old)
    assert n.templates["core"] == "resolve_v14" and o.templates["core"] == "resolve_v12"
    assert {k: v for k, v in n.templates.items() if k != "core"} == {k: v for k, v in o.templates.items() if k != "core"}
    assert (n.design, n.conditions, n.resolution_gate["plan_only_resolved_min"], n.llm_view, n.factor_values) == (
        o.design, o.conditions, o.resolution_gate["plan_only_resolved_min"], o.llm_view, o.factor_values)
    assert {k: v for k, v in n.llm.items() if k != "mock_policy"} == {k: v for k, v in o.llm.items() if k != "mock_policy"}
    assert n.llm["mock_policy"] == "resolution_make_way_rehearsal_v1" and n.llm["client"] == "mock"
    changed = {k for k, v in n.protocol.as_dict().items() if o.protocol.as_dict().get(k) != v}
    assert changed == also and n.protocol.standoff_reask_s == 1.0


def test_no_other_config_names_resolve_v14():
    for path in sorted((PACKAGE_ROOT / "configs" / "resolution").glob("*.yaml")):
        raw = load_yaml(path)
        if not E.is_resolution_config(raw) or path.name.startswith(("rf73_", "rf74_")):  # issue #200: RF-74 is RF-73 asking one first
            continue
        assert (raw.get("templates") or {}).get("core") != "resolve_v14", path.name


@pytest.mark.parametrize("config, name", [(ENDS, "rf73_round2_passage_make_way"), (INSIDE, "rf73_round2_passage_inside_make_way")])
def test_the_cap_matches_claude_md(config, name):
    recorded = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    cap = load_yaml(resolve_path(config))["budget"]["cap_usd"]
    if "**Approved for issue #199 only" not in recorded:
        assert cap == 0.0  # no paid call before the approval is recorded
    else:
        assert f"`experiment_name: {name}`" in recorded or "rf73_round2_passage" in recorded
