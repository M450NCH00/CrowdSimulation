"""Issue #185 (RF-68): round 2's passage with the two starting before its two ends.

``corridor_to_bottleneck`` takes a start per person (``start_setback: [west, east]``) with an
``exit_setback``; a single number lays the corridor out as before. ``passage_from_ends_v1`` is the
passage of ``passage_meet_middle_v1`` with the two outside it, and the case set ``rf68_passage_v1``
was cut from its plain-ORCA runs. ``passage_from_ends_v2`` starts each on the centre line
(``start_lateral_offset`` 0), and the case set ``rf68_passage_v2``, the one RF-68 runs on, from it."""

from __future__ import annotations

import json

import pytest

from helpers import crowd
from negsim.configutil import PACKAGE_ROOT, ConfigError


def _shape(spec):
    return [(agent.group, agent.start.xy, agent.goal, list(agent.path.points)) for agent in spec.agents]


def test_a_single_setback_lays_the_corridor_out_as_before():
    """The shipped bottleneck config, and the same number written again, give the layout of issue #26."""
    spec = crowd("corridor_to_bottleneck")
    assert spec.geometry["start_setback"] == 7.0 and "exit_setback" not in spec.geometry
    east, west = spec.agents
    assert east.start.xy == (-9.0, -0.4) and east.goal == (9.0, -0.4)
    assert west.start.xy == (9.0, 0.4) and west.goal == (-9.0, 0.4)
    assert _shape(crowd("corridor_to_bottleneck", geometry={"start_setback": 7.0})) == _shape(spec)


def test_a_start_per_person():
    spec = crowd("corridor_to_bottleneck", geometry={"start_setback": [1.0, 3.0], "exit_setback": 7.0})
    east, west = spec.agents
    assert east.start.xy == (-3.0, -0.4) and east.goal == (9.0, -0.4)  # 1 m before the west end, 7 m beyond the east
    assert west.start.xy == (5.0, 0.4) and west.goal == (-9.0, 0.4)  # 3 m before the east end
    assert list(east.path.points[1:3]) == [(-2.6, 0.0), (2.6, 0.0)] and list(west.path.points[1:3]) == [(2.6, 0.0), (-2.6, 0.0)]


@pytest.mark.parametrize(
    "geometry, message",
    [
        ({"start_setback": [2.0, 2.0]}, "needs exit_setback"),
        ({"start_setback": 7.0, "exit_setback": 7.0}, "only with start_setback as a list"),
        ({"start_setback": [2.0, 2.0], "exit_setback": 7.0, "flow": "merging"}, "needs flow: opposing"),
        ({"start_setback": [0.5, 2.0], "exit_setback": 7.0}, "merge_distance < start_setback"),
        ({"start_setback": [2.0, 9.0], "exit_setback": 7.0}, "start_setback <= approach_length"),
        ({"start_setback": [2.0, 2.0], "exit_setback": 9.0}, "exit_setback <= approach_length"),
        ({"start_setback": [2.0], "exit_setback": 7.0}, "expected a list of 2 numbers"),
        ({"start_lateral_offset": 0.0}, "only with start_setback as a list"),
        ({"start_setback": [2.0, 2.0], "exit_setback": 7.0, "start_lateral_offset": 0.9}, "outside the wide part"),
    ],
)
def test_bad_starts_are_refused(geometry, message):
    with pytest.raises(ConfigError, match=message):
        crowd("corridor_to_bottleneck", geometry=geometry)


def test_starting_on_the_centre_line():
    spec = crowd("corridor_to_bottleneck", geometry={"start_setback": [1.0, 3.0], "exit_setback": 7.0, "start_lateral_offset": 0.0})
    east, west = spec.agents
    assert east.start.xy == (-3.0, 0.0) and east.goal == (9.0, -0.4)  # on the line, still ending on its own right
    assert west.start.xy == (5.0, 0.0) and west.goal == (-9.0, 0.4)


@pytest.mark.parametrize("version", ["passage_from_ends_v1", "passage_from_ends_v2"])
def test_the_passage_from_its_ends_is_round_2s_passage(version):
    """The same passage, approaches, bodies and backing speed as passage_meet_middle_v1; only the starts differ."""
    ends, middle = crowd(version), crowd("passage_meet_middle_v1")
    assert ends.geometry["start_setback"] == [2.0, 2.0] and ends.geometry["exit_setback"] == middle.geometry["exit_setback"]
    (a,), (b,) = ends.single_file_segments, middle.single_file_segments
    assert (a.width, a.rect.xmin, a.rect.xmax, a.rect.ymin, a.rect.ymax) == (b.width, b.rect.xmin, b.rect.xmax, b.rect.ymin, b.rect.ymax)
    assert [agent.goal for agent in ends.agents] == [agent.goal for agent in middle.agents]
    for x, y in zip(ends.agents, middle.agents):
        assert (x.radius, x.preferred_speed, x.max_speed, x.backing_speed_mps) == (y.radius, y.preferred_speed, y.max_speed, y.backing_speed_mps)
        assert x.initial_speed == x.preferred_speed and x.single_file_stretches[0][1] > 0.0  # walking, and outside the passage


@pytest.mark.parametrize(
    "case_id, version, starts, to_segment, distance",
    [
        ("bottleneck_da3cecb4", "v1", [2.0, 2.0], [1.538, 1.538], 8.04),
        ("bottleneck_8fc634fa", "v1", [1.0, 3.0], [0.769, 2.308], 8.04),
        ("bottleneck_717becf7", "v2", [2.0, 2.0], [1.538, 1.538], 8.0),  # rf68_passage_v2, the ones RF-68 runs on
        ("bottleneck_8a3b1bd7", "v2", [1.0, 3.0], [0.769, 2.308], 8.0),
    ],
)
def test_the_frozen_cases(case_id, version, starts, to_segment, distance):
    """Each case starts at step 0, walking, about 8 m apart (inside llm_view_v2's 10 m); v2's head-on on the line."""
    case = json.loads((PACKAGE_ROOT / "cases" / f"{case_id}.v1.json").read_text(encoding="utf-8"))
    assert case["scenario"]["file"] == f"configs/scenarios/passage_from_ends_{version}.yaml"
    assert case["scenario"]["geometry"]["start_setback"] == starts
    assert case["snapshot"]["step"] == 0 and case["snapshot"]["pair"]["distance_m"] == pytest.approx(distance, abs=0.01)
    for agent, seconds in zip(("0", "1"), to_segment):
        record = case["snapshot"]["agent"][agent]
        assert record["speed_mps"] == pytest.approx(1.3) and not record["in_segment"]
        assert record["time_to_segment_s"] == pytest.approx(seconds, abs=1e-3)
