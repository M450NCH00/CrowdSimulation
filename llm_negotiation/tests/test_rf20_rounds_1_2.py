"""Issue #76 (RF-20), task 5: the passage crowd scenario and the rule-set evaluation of rounds 1 and 2 together.

The scenario is round 2's passage (``corridor_to_bottleneck``'s walls and segment) with a column of people at each
end; the two-person scenario is unchanged. The two configs run RF-67's five scenarios unchanged plus the passage
crowd, and differ only in which of round 1's keep left and round 2's keep right outranks the other (the user's
"Test both ways", 2026-12-10).
"""

from __future__ import annotations

import copy

import pytest
import yaml

from helpers import crowd
from negsim.configutil import PACKAGE_ROOT, ConfigError
from negsim.scenarios import build_crowd_scenario, load_crowd_scenario, load_scenario_config

CFG = PACKAGE_ROOT / "configs" / "rule_set_evaluation"
SCENARIO = PACKAGE_ROOT / "configs" / "scenarios" / "passage_crowd_v1.yaml"
KEEP_LEFT, SIDESTEP = "ext_head_on_4fbf705e5f", "ext_head_on_47a47cc01b"
CLEARANCE, KEEP_RIGHT = "ext_single_file_segment_645ea73d35", "ext_single_file_segment_00c3ff905c"


def _load(name):
    return yaml.safe_load((CFG / name).read_text(encoding="utf-8"))


def _raw():
    return yaml.safe_load(SCENARIO.read_text(encoding="utf-8"))


# --- the scenario ----------------------------------------------------------------------------------------------


def test_the_passage_crowd_is_two_columns_of_ten_five_metres_apart():
    spec = crowd("passage_crowd_v1")
    g = spec.geometry
    assert (g["agents_per_direction"], g["spawn_spacing"], g["bottleneck_width"], g["bottleneck_length"]) == (10, 5.0, 0.8, 4.0)
    assert len(spec.agents) == 20
    east, west = spec.agents[:10], spec.agents[10:]
    half, jitter = g["bottleneck_length"] / 2.0, g["spawn_jitter"]
    for index, (a, b) in enumerate(zip(east, west)):
        expected = half + g["start_setback"] + index * g["spawn_spacing"]
        assert abs(a.start.x + expected) <= jitter + 1e-9 and abs(b.start.x - expected) <= jitter + 1e-9
        # Each column starts on its own right: south walking east, north walking west.
        assert abs(a.start.y + g["lateral_offset"]) <= jitter + 1e-9 and abs(b.start.y - g["lateral_offset"]) <= jitter + 1e-9
        assert a.goal == pytest.approx((half + g["exit_setback"], -g["lateral_offset"]))
        assert b.goal == pytest.approx((-(half + g["exit_setback"]), g["lateral_offset"]))
    # The front of each column is first, and the columns keep their order despite the jitter.
    assert [a.start.x for a in east] == sorted((a.start.x for a in east), reverse=True)
    assert [b.start.x for b in west] == sorted(b.start.x for b in west)
    (segment,) = spec.single_file_segments
    assert segment.width == 0.8 and (segment.rect.xmin, segment.rect.xmax) == (-2.0, 2.0)


def test_its_walls_and_segment_are_the_two_person_passage_s():
    people, pair = crowd("passage_crowd_v1"), crowd("corridor_to_bottleneck")
    assert people.single_file_segments == pair.single_file_segments
    # The two inner blocks are the same; the outer walls are longer, for the longer approaches.
    assert people.obstacles[2:] == pair.obstacles[2:]


def test_the_same_seed_gives_the_same_starts_and_another_seed_others():
    raw = _raw()
    a, b = build_crowd_scenario(raw), build_crowd_scenario(copy.deepcopy(raw))
    assert [x.start for x in a.agents] == [x.start for x in b.agents]
    other = build_crowd_scenario({**copy.deepcopy(raw), "seed": 77})
    assert [x.start for x in a.agents] != [x.start for x in other.agents]


@pytest.mark.parametrize(
    "change, message",
    [
        ({"approach_length": 40.0}, "Lengthen the approach"),
        ({"spawn_jitter": 2.6}, "spawn_jitter"),
        ({"bottleneck_width": 1.75}, "bottleneck_width must be less"),
        ({"exit_setback": 60.0}, "exit_setback"),
        ({"start_setback": 0.6}, "merge_distance < start_setback"),
    ],
)
def test_a_layout_that_does_not_fit_is_refused(change, message):
    raw = _raw()
    raw["geometry"].update(change)
    with pytest.raises(ConfigError, match=message):
        build_crowd_scenario(raw)


def test_a_segment_wide_enough_to_pass_in_is_refused():
    raw = _raw()
    raw["geometry"]["bottleneck_width"] = 1.2
    with pytest.raises(ConfigError, match="single-file"):
        build_crowd_scenario(raw)


def test_the_two_person_passage_is_unchanged():
    # Its scenario type still takes two people only, and its config is not this one.
    spec = crowd("corridor_to_bottleneck")
    assert len(spec.agents) == 2
    assert load_scenario_config("configs/scenarios/corridor_to_bottleneck.yaml")["type"] == "corridor_to_bottleneck"


# --- the two configs ---------------------------------------------------------------------------------------------


def test_rounds_1_2_runs_rf67s_five_scenarios_unchanged_and_the_passage_crowd():
    ours, rf67 = _load("rf20_rounds_1_2.yaml"), _load("rf67_realistic.yaml")
    assert ours["scenarios"][:5] == rf67["scenarios"]
    names = [s["name"] for s in ours["scenarios"][5:]]
    assert names == ["passage_crowd_realistic", "passage_crowd_stress"]
    for s in ours["scenarios"][5:]:
        assert s["scenario"] == "configs/scenarios/passage_crowd_v1.yaml"
    for key in ("baseline", "seed", "seeds", "alpha", "verdict_rule", "logging"):
        assert ours[key] == rf67[key], key
    # Round 1's two rules are RF-67's, the same versions from the same databases.
    for rule in (KEEP_LEFT, SIDESTEP):
        assert ours["rules"][rule] == rf67["rules"][rule]


def test_rounds_1_2_ranks_clearance_over_keep_right_over_keep_left():
    rules = _load("rf20_rounds_1_2.yaml")["rules"]
    assert rules[CLEARANCE]["priority"] == 520 and rules[KEEP_RIGHT]["priority"] == 510
    assert "priority" not in rules[KEEP_LEFT]  # its translated 500
    arms = {a["name"]: a for a in _load("rf20_rounds_1_2.yaml")["arms"]}
    assert arms["rounds_1_2"]["rules"] == [KEEP_LEFT, CLEARANCE, KEEP_RIGHT]
    assert arms["round_2"]["rules"] == [CLEARANCE, KEEP_RIGHT]
    assert {"keep_left", "sidestep_right", "r2_clearance", "r2_keep_right", "reference_default"} <= set(arms)


def test_keep_left_wins_is_the_other_order_on_the_passage_scenarios_only():
    ours, other = _load("rf20_rounds_1_2.yaml"), _load("rf20_rounds_1_2_keep_left_wins.yaml")
    rules = other["rules"]
    assert rules[KEEP_LEFT]["priority"] == 515 and rules[KEEP_RIGHT]["priority"] == 510 and rules[CLEARANCE]["priority"] == 520
    assert [a["name"] for a in other["arms"]] == ["rounds_1_2_keep_left_wins"]
    assert other["arms"][0]["rules"] == [KEEP_LEFT, CLEARANCE, KEEP_RIGHT]
    passage = [s for s in ours["scenarios"] if "bottleneck" in s["scenario"] or "passage_crowd" in s["scenario"]]
    assert other["scenarios"] == passage
    for key in ("baseline", "seed", "seeds", "alpha", "verdict_rule", "logging"):
        assert other[key] == ours[key], key
    for rule in (CLEARANCE, KEEP_RIGHT):
        assert {k: v for k, v in rules[rule].items() if k not in ("priority", "reason")} == \
            {k: v for k, v in ours["rules"][rule].items() if k not in ("priority", "reason")}


def test_round_2s_rules_fire_only_under_one_metre_so_the_flows_do_not_need_the_other_order():
    # The reason the other order runs on the passage scenarios only: both round 2 rules need a passage under 1.0 m,
    # and RF-67's flows are 1.75 m wide.
    root = PACKAGE_ROOT / "runs/rf20_round2_passage_translation/rule_db_staging/extracted/rules"
    for rule in (CLEARANCE, KEEP_RIGHT):
        written = yaml.safe_load((root / f"{rule}.v2.yaml").read_text(encoding="utf-8"))
        assert written["when"] == {"all": [{"field": "pair.min_corridor_width_m", "op": "<", "value": 1.0, "unit": "m"}]}
    for s in _load("rf67_realistic.yaml")["scenarios"]:
        if "narrow_flow" in s["name"]:
            assert s["scenario_overrides"]["geometry"]["width"] == 1.75
