"""Round 3's scenario (``docs/resolution.md``, D17; issue #77, RF-21): someone behind says "excuse me".

A faster walker comes up behind a slower one in a corridor (``corridor_overtaking``). It is a passing
scenario: the conflict prediction, the conflict zone (a disc round the closest approach, since the corridor
is wide enough for two once the one in front moves over), "resolved", and the events ``other_passes`` and
``other_stops`` are :class:`~negsim.resolution.scenarios.passing.PassingScenario`'s, unchanged. Its own
template, ``scenario_overtaking_v1``, words ``other_passes`` for two people walking the same way and adds
one event:

- ``they_have_moved_aside``: the partner has left room beside them for this agent to pass: on one side of the
  partner, the free width between the partner's body and the nearest wall (measured square to the partner's
  direction of travel, out to ``ROOM_LOOK_M``) is at least this agent's body width and the scenario's safety
  margin. With no wall within reach on a side, that side counts as room. **[design, WORK_LOG-77.md]** It reads
  the state at the start of a step, as the other events do.

Its outcome columns add, for the analysis round 2 showed it needs (how far people step aside): each member's
largest distance from the corridor's centre line during the encounter (``max_aside_m_<agent>``).
"""

from __future__ import annotations

import math
from typing import Any, Mapping, Optional, Sequence

from ..scenario import EventContext
from .passing import PassingScenario, _along, _separating, closest_gap, desired_velocity

#: How far to each side of the partner the room test looks for a wall (m). Beyond it a side counts as open.
#: **[design]** Twice the 1.75 m corridor of round 1, so any corridor of the rounds so far is seen whole.
ROOM_LOOK_M = 3.5


def _ray_to_rect(origin: tuple[float, float], direction: tuple[float, float], rect: Any) -> Optional[float]:
    """Distance along a ray to an axis-aligned rectangle (slab method), or ``None`` if it misses."""
    t_near, t_far = -math.inf, math.inf
    for o, d, lo, hi in ((origin[0], direction[0], rect.xmin, rect.xmax), (origin[1], direction[1], rect.ymin, rect.ymax)):
        if abs(d) < 1e-12:
            if o < lo or o > hi:
                return None
            continue
        t1, t2 = (lo - o) / d, (hi - o) / d
        t_near, t_far = max(t_near, min(t1, t2)), min(t_far, max(t1, t2))
    if t_near > t_far or t_far < 0.0:
        return None
    return max(t_near, 0.0)


def side_room(simulation: Any, agent: Any) -> tuple[float, float]:
    """The free width to the left and to the right of ``agent``'s body, square to its direction of travel,
    up to ``ROOM_LOOK_M`` (an open side reads as ``ROOM_LOOK_M``)."""
    heading = agent.spec.path.heading_at(agent.path_s)
    left = (-math.sin(heading), math.cos(heading))
    out = []
    for direction in (left, (-left[0], -left[1])):
        hits = [t for rect in simulation.spec.obstacles if (t := _ray_to_rect(agent.pose.xy, direction, rect)) is not None]
        out.append(min([ROOM_LOOK_M, *hits]) - agent.spec.radius)
    return out[0], out[1]


#: Issue #77: closer to the centre line than this, nobody has moved to a side (m). **[design]**
ASIDE_MIN_M = 0.05


class OvertakingScenario(PassingScenario):
    TEMPLATE = "scenario_overtaking_v1"
    CASE_TYPES = ("corridor_overtaking",)

    def happened(self, event: str, context: EventContext) -> bool:
        if event == "they_have_moved_aside":
            me, other = context.agent, context.partner
            if other.goal_time is not None:
                return True
            need = 2.0 * me.spec.radius + context.simulation.spec.single_file_safety_margin
            return max(side_room(context.simulation, other)) >= need
        if event == "other_passes":
            # Issue #77: one of the two has passed the other once the one who started behind is clear ahead (by the
            # two radii and the safety margin, along the way) and the two are moving apart. The passing plug-in's
            # reading (the other behind me and moving away), written for people meeting head-on, holds for the one
            # in front from the start: there it ended the front's step as soon as the two drifted apart sideways,
            # with the one behind still behind. And with only the centres level, both stepped back to the centre
            # line side by side (a 0.08 m near miss in a scripted pass).
            me, other, memory = context.agent, context.partner, context.memory
            if other.goal_time is not None:
                return True
            along = _along(me, other)
            memory.setdefault("behind_at_start", along < 0.0)  # the other started behind me
            clear = me.spec.radius + other.spec.radius + context.simulation.spec.single_file_safety_margin
            ahead_now = along > clear if memory["behind_at_start"] else along < -clear
            return ahead_now and _separating(me, other)
        return super().happened(event, context)

    def conflict_predicted(self, simulation: Any, i: int, j: int) -> bool:
        """The passing plug-in's prediction, and one more case (issue #77): two people walking the same way
        who are separating only because the one behind has slowed down have not passed each other. While
        their own paces, from where they are, would still bring them within touching distance (the two radii
        and the safety margin), the conflict stays. Without this, the one behind slowing to follow ends the
        encounter as passed after one step, before anyone has overtaken."""
        if super().conflict_predicted(simulation, i, j):
            return True
        a, b = simulation.world.agents[i], simulation.world.agents[j]
        if a.done or b.done:
            return False
        reach = a.spec.radius + b.spec.radius + simulation.spec.single_file_safety_margin
        gap = closest_gap(a.pose.xy, desired_velocity(a), b.pose.xy, desired_velocity(b))
        return gap is not None and gap < reach

    def outcome_columns(self, simulation: Any, track: Sequence[Any], agents: Sequence[int], start_step: int, general: Mapping[str, Any]) -> dict[str, Any]:
        columns = super().outcome_columns(simulation, track, agents, start_step, general)
        rows = [row for row in track if row.step >= start_step]
        for agent in agents:
            columns[f"max_aside_m_{agent}"] = round(max((abs(row.bodies[agent].xy[1]) for row in rows), default=0.0), 3)
            # Issue #77: the side they moved to, facing the way they walk (+x): y > 0 is their left. None
            # within 0.05 m of the centre line. **[design]**
            far = max(rows, key=lambda row: abs(row.bodies[agent].xy[1]), default=None)
            y = far.bodies[agent].xy[1] if far is not None else 0.0
            columns[f"aside_side_{agent}"] = None if abs(y) < ASIDE_MIN_M else ("left" if y > 0.0 else "right")
        # Issue #77: whether the one who started behind got past, and when: their centre ahead of the other's
        # along the corridor (+x) by the two radii, before the other has arrived.
        behind, ahead = sorted(agents, key=lambda agent: (rows[0].bodies[agent].xy[0], agent)) if rows else tuple(agents)
        radii = simulation.world.agents[behind].spec.radius + simulation.world.agents[ahead].spec.radius
        past = next((row for row in rows if not row.bodies[ahead].done and (
            row.bodies[behind].done or row.bodies[behind].xy[0] - row.bodies[ahead].xy[0] >= radii)), None)
        columns["behind"] = behind
        columns["got_past"] = past is not None
        columns["got_past_s"] = round(past.step * simulation.world.dt - start_step * simulation.world.dt, 3) if past is not None else None
        return columns

    def resolved(self, columns: Mapping[str, Any]) -> bool:
        """Issue #77: the one behind got past within the time limit, with no collision, near miss or deadlock."""
        return bool(columns["got_past"]) and not (columns["collision"] or columns["near_miss"] or columns["deadlock"])
