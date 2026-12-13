"""Two crowds that meet at a stretch of corridor only one person can use at a time (issue #76, RF-20).

The layout of :mod:`corridor_to_bottleneck`, with a crowd at each end in place of one person::

      ==================================================================   outer wall
                             +--------------+
       o o o o o  ---->      |  wall block  |      <----  o o o o o
       .........             +--------------+             .........   y = 0
                               single file
                             +--------------+
                             |  wall block  |
                             +--------------+
      ==================================================================   outer wall
                       x = -length / 2   x = +length / 2

``agents_per_direction`` people start at each end, one behind the other, ``spawn_spacing``
apart, in a column ``lateral_offset`` to their own right of the centre line (south walking
east, north walking west, as the two people of ``corridor_to_bottleneck`` start). The front
of each column is ``start_setback`` before the mouth of the segment it walks into. Each path
joins the centre line ``merge_distance`` before that mouth, runs through the segment, leaves
the centre line the same distance after the far mouth, and ends ``exit_setback`` beyond it,
``lateral_offset`` to the walker's right. Agents 0 to N - 1 walk east (agent 0 at the front),
agents N to 2N - 1 walk west.

``spawn_jitter`` moves each start by a random amount from the scenario's seed, as in
``bidirectional_flow``: a column of people exactly alike, exactly in line, is a symmetric
case ORCA cannot resolve (``docs/orca.md``, section 6).

Why a new scenario rather than a key of ``corridor_to_bottleneck``: that scenario and its
frozen cases are two people by construction (its ``check`` and the Step 1 runs that use it),
and the user asked for a new file with the old one unchanged (``WORK_LOG-76.md``,
2026-12-10). The walls and the segment are laid out exactly as there.
"""

from __future__ import annotations

import random
from typing import Any, Mapping

from ..configutil import ConfigError, as_number, check_keys
from ..core.geometry import Polyline, Rect
from .crowd_base import CrowdLayout, CrowdScenario, CrowdScenarioSpec, Placement, SingleFileSegment, whole_number

_LENGTHS = (
    "approach_width",
    "approach_length",
    "bottleneck_width",
    "bottleneck_length",
    "merge_distance",
    "lateral_offset",
    "start_setback",
    "exit_setback",
    "spawn_spacing",
)


class PassageCrowdScenario(CrowdScenario):
    type_name = "passage_crowd"

    def geometry(self, raw: Mapping[str, Any], where: str) -> dict[str, Any]:
        check_keys(raw, where, (*_LENGTHS, "agents_per_direction"), ("spawn_jitter", "wall_thickness"))
        geometry: dict[str, Any] = {
            key: as_number(raw[key], f"{where}.{key}", minimum=0.0, strict_minimum=True) for key in _LENGTHS
        }
        geometry["agents_per_direction"] = whole_number(
            raw["agents_per_direction"], f"{where}.agents_per_direction", minimum=1
        )
        geometry["spawn_jitter"] = as_number(raw.get("spawn_jitter", 0.0), f"{where}.spawn_jitter", minimum=0.0)
        geometry["wall_thickness"] = as_number(
            raw.get("wall_thickness", 0.5), f"{where}.wall_thickness", minimum=0.0, strict_minimum=True
        )
        g = geometry
        if g["bottleneck_width"] >= g["approach_width"]:
            raise ConfigError(f"{where}: bottleneck_width must be less than approach_width")
        if g["lateral_offset"] + g["spawn_jitter"] >= g["approach_width"] / 2.0:
            raise ConfigError(f"{where}: lateral_offset (with spawn_jitter) puts the agents outside the wide part of the corridor")
        if g["spawn_jitter"] * 2.0 >= g["spawn_spacing"]:
            raise ConfigError(f"{where}: spawn_jitter must be less than half spawn_spacing, so that the column keeps its order")
        if not g["merge_distance"] < g["exit_setback"] <= g["approach_length"]:
            raise ConfigError(
                f"{where}: need merge_distance < exit_setback <= approach_length (a path leaves the centre line in "
                "the wide part and ends inside it)"
            )
        back = g["start_setback"] + (g["agents_per_direction"] - 1) * g["spawn_spacing"] + g["spawn_jitter"]
        if not g["merge_distance"] < g["start_setback"] - g["spawn_jitter"]:
            raise ConfigError(f"{where}: need merge_distance < start_setback - spawn_jitter (the front starts before its path joins the centre line)")
        if back > g["approach_length"]:
            raise ConfigError(
                f"{where}: {g['agents_per_direction']} agents per direction, {g['spawn_spacing']} m apart from "
                f"{g['start_setback']} m before the mouth, reach {back:.1f} m back, beyond approach_length "
                f"({g['approach_length']} m). Lengthen the approach."
            )
        return geometry

    def layout(self, geometry: Mapping[str, Any], seed: int) -> CrowdLayout:
        g = geometry
        half_length = g["bottleneck_length"] / 2.0
        half_narrow, half_wide = g["bottleneck_width"] / 2.0, g["approach_width"] / 2.0
        far = half_length + g["approach_length"]
        x_merge = half_length + g["merge_distance"]
        x_goal = half_length + g["exit_setback"]
        y_off, jitter = g["lateral_offset"], g["spawn_jitter"]
        rng = random.Random(seed)

        placements = []
        for sign, group in ((1.0, "eastbound"), (-1.0, "westbound")):
            # Each keeps to its own right in the wide parts: south walking east, north walking west.
            y_side = -sign * y_off
            for index in range(g["agents_per_direction"]):
                x = -sign * (half_length + g["start_setback"] + index * g["spawn_spacing"])
                y = y_side
                if jitter > 0.0:
                    x += rng.uniform(-jitter, jitter)
                    y += rng.uniform(-jitter, jitter)
                start, goal = (x, y), (sign * x_goal, y_side)
                path = Polyline([start, (-sign * x_merge, 0.0), (sign * x_merge, 0.0), goal])
                placements.append(Placement(start, goal, path, group))

        t = g["wall_thickness"]
        walls = (
            Rect(-far, half_wide, far, half_wide + t),
            Rect(-far, -half_wide - t, far, -half_wide),
            Rect(-half_length, half_narrow, half_length, half_wide),
            Rect(-half_length, -half_wide, half_length, -half_narrow),
        )
        segment = SingleFileSegment(
            "bottleneck", Rect(-half_length, -half_narrow, half_length, half_narrow), g["bottleneck_width"]
        )
        return CrowdLayout(tuple(placements), walls, (segment,))

    def check(self, spec: CrowdScenarioSpec) -> None:
        narrow, wide = spec.geometry["bottleneck_width"], spec.geometry["approach_width"]
        widest = sorted((2.0 * agent.radius for agent in spec.agents), reverse=True)
        if len(widest) >= 2 and widest[-1] * 2.0 <= narrow:
            raise ConfigError(
                f"scenario '{self.type_name}': two of the narrowest agents could pass each other in a segment "
                f"{narrow:.2f} m wide; it is meant to be single-file"
            )
        if len(widest) >= 2 and widest[0] + widest[1] >= wide:
            raise ConfigError(
                f"scenario '{self.type_name}': the two widest agents ({widest[0] + widest[1]:.2f} m together) cannot "
                f"pass in the wide part of the corridor ({wide:.2f} m)"
            )
