"""A faster walker coming up behind a slower one in a corridor with walls (issue #77, RF-21, round 3).

::

      ================================================================   wall   y = +width / 2
        agent 0 (faster)  ---->        agent 1 (slower)  -->                goals
      ================================================================   wall   y = -width / 2
        x = 0                          x = headway                          x = travel_distance

Issue #26's ``overtaking`` has no walls, so the one behind can always go round. Here the corridor is
narrow enough that the one behind gets past only if the one in front moves over (round 3: "someone
behind says excuse me"). The two preferred speeds are set per agent in the config
(``agents.overrides``), the faster behind. With both lateral offsets zero the faster is exactly behind
the slower and neither wall is nearer.

The walls run from ``-wall_margin`` to ``travel_distance + wall_margin`` so that neither agent starts or
ends at an open end.
"""

from __future__ import annotations

from typing import Any, Mapping

from ..configutil import ConfigError, as_number, check_keys
from ..core.geometry import Polyline, Rect
from .crowd_base import CrowdLayout, CrowdScenario, CrowdScenarioSpec, Placement, number_list


class CorridorOvertakingScenario(CrowdScenario):
    type_name = "corridor_overtaking"

    def geometry(self, raw: Mapping[str, Any], where: str) -> dict[str, Any]:
        check_keys(raw, where, ("width", "headway", "travel_distance"), ("lateral_offsets", "wall_thickness", "wall_margin"))
        geometry: dict[str, Any] = {
            key: as_number(raw[key], f"{where}.{key}", minimum=0.0, strict_minimum=True)
            for key in ("width", "headway", "travel_distance")
        }
        geometry["wall_thickness"] = as_number(raw.get("wall_thickness", 0.5), f"{where}.wall_thickness", minimum=0.0, strict_minimum=True)
        geometry["wall_margin"] = as_number(raw.get("wall_margin", 2.0), f"{where}.wall_margin", minimum=0.0)
        geometry["lateral_offsets"] = list(number_list(raw.get("lateral_offsets", [0.0, 0.0]), f"{where}.lateral_offsets", 2))
        if geometry["headway"] >= geometry["travel_distance"]:
            raise ConfigError(f"{where}: headway must be less than travel_distance, or the slower agent starts at its goal")
        half = geometry["width"] / 2.0
        for k, y in enumerate(geometry["lateral_offsets"]):
            if abs(y) >= half:
                raise ConfigError(f"{where}.lateral_offsets[{k}]: {y} m is outside a corridor {geometry['width']} m wide")
        return geometry

    def layout(self, geometry: Mapping[str, Any], seed: int) -> CrowdLayout:
        headway, distance = geometry["headway"], geometry["travel_distance"]
        half, thickness, margin = geometry["width"] / 2.0, geometry["wall_thickness"], geometry["wall_margin"]
        y0, y1 = geometry["lateral_offsets"]
        behind = Placement((0.0, y0), (distance, y0), Polyline([(0.0, y0), (distance, y0)]), "behind")
        ahead = Placement((headway, y1), (distance, y1), Polyline([(headway, y1), (distance, y1)]), "ahead")
        walls = (
            Rect(-margin, half, distance + margin, half + thickness),
            Rect(-margin, -half - thickness, distance + margin, -half),
        )
        return CrowdLayout((behind, ahead), walls)

    def check(self, spec: CrowdScenarioSpec) -> None:
        behind, ahead = spec.agents
        if behind.preferred_speed <= ahead.preferred_speed:
            raise ConfigError(
                f"scenario '{self.type_name}': agent 0 starts behind and must be the faster one, but its preferred speed "
                f"is {behind.preferred_speed} m/s against {ahead.preferred_speed} m/s for agent 1. Set the two speeds "
                "under agents.overrides."
            )
        half = spec.geometry["width"] / 2.0
        for agent, y in zip(spec.agents, spec.geometry["lateral_offsets"]):
            if abs(y) + agent.radius > half:
                raise ConfigError(
                    f"scenario '{self.type_name}': agent {agent.agent_id} ({agent.radius} m radius) starting {y} m off the "
                    f"centre line overlaps a wall of a corridor {spec.geometry['width']} m wide"
                )
