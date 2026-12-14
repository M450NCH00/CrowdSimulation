"""A fixed "make way" step (issue #199, RF-73; ``resolve_v14``).

Under a core template with ``make_way: true``, a step may be ``{"make_way": "left"}`` (or
``"right"``) in place of a move the agent builds itself. This module turns it into steps the
executor already carries out (:class:`~negsim.resolution.reply.Step`), as the menu does for its
options (``negsim.resolution.menu``), so that the executor, the replay, ``code_plan`` and the
analyses read it as any plan:

1. **Back out**, if needed: if the agent's centre is less than its body radius plus
   ``CLEAR_OF_ENTRANCE_M`` before the entrance of the narrow stretch ahead of it (or inside it),
   it walks backwards (``back_up_m``) until it is that far before the entrance. Otherwise no
   back-up step. The entrance is the near end of the scenario's single-file rectangle the agent is
   in or walking towards (``_entrance``), measured from where the agent is: not from the path's
   stretches, whose entry is where a path starts if it starts inside one, and not from its
   progress along the path (``path_s`` never decreases, so after a back-up it is ahead of the body).
2. **Stand aside**: a sidestep to the chosen side, at ``SIDESTEP_DEGREES`` to the path at the
   agent's usual speed, as far as the wall allows from where the back-up ends (the distance from
   the centre to the wall across the path, less the body radius, less the menu's
   ``WALL_MARGIN_M``). With no wall in range on that side, ``NO_WALL_SIDESTEP_M``. With less room
   than the menu's ``MIN_SIDESTEP_M``, no sidestep, and the reply is flagged ``no_room:<side>``.
3. **Wait**: stand still until the other person has passed (``other_passes``).

After the last step the agent walks on, as after any plan. The reply is flagged
``make_way:<side>``.

**The amounts are placeholders** **[design]**, the assistant's (issue #199): 0.30 m clear of the
entrance leaves room for the sidestep's forward drift (about 0.15 m at 75 degrees for 0.6 m aside);
75 degrees rather than 90 so that someone stepping aside is not described to the other as walking
backwards (``perceive.body_of`` calls any velocity against the path "backing", and a 90 degree move
slowed by a wall can have a small backward part).
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any, Optional

from .menu import MIN_SIDESTEP_M, WALL_MARGIN_M

SIDES = ("left", "right")
#: How far before the stretch's entrance, beyond the body radius, a back-up leaves the agent (m).
CLEAR_OF_ENTRANCE_M = 0.30
#: The angle to the path the agent moves aside at (degrees; the reply format allows 0 to 90).
SIDESTEP_DEGREES = 75.0
#: How far aside with no wall in range on that side (m): the passage's own corridor always has one.
NO_WALL_SIDESTEP_M = 0.8
#: The event the wait ends at (the passing scenarios' ``other_passes``).
WAIT_UNTIL = "other_passes"
#: Back-ups shorter than this are left out (m), as the executor ends a back-up within this much.
MIN_BACK_UP_M = 0.05


@dataclass(frozen=True)
class MakeWayPlace:
    """What expanding a make-way step needs of an agent at a decision point."""

    back_up_m: float  # 0.0: no back-up
    room_left_m: Optional[float]  # centre to wall across the path, from where the back-up ends
    room_right_m: Optional[float]
    radius_m: float
    usual_speed_mps: float

    def as_dict(self) -> dict[str, Any]:
        return {
            "back_up_m": round(self.back_up_m, 3),
            "room_left_m": None if self.room_left_m is None else round(self.room_left_m, 3),
            "room_right_m": None if self.room_right_m is None else round(self.room_right_m, 3),
            "radius_m": self.radius_m, "usual_speed_mps": self.usual_speed_mps,
        }


def _entrance(position: tuple[float, float], heading: float, rects: Any) -> Optional[float]:
    """How far ``position`` is past the entrance of the narrow stretch it is in or walking towards
    along ``heading`` (> 0: inside it), or None if there is none. A stretch is a scenario's
    single-file rectangle that the line through ``position`` along ``heading`` crosses and whose
    far end is still ahead. Measured on the rectangle itself, not on the path's stretches: a path
    that starts inside a stretch (round 2's face-to-face layout) records its entry where it
    starts, not at the stretch's end."""
    ux, uy = math.cos(heading), math.sin(heading)
    nx, ny = -uy, ux
    x, y = position
    best = None
    for rect in rects:
        corners = ((rect.xmin, rect.ymin), (rect.xmin, rect.ymax), (rect.xmax, rect.ymin), (rect.xmax, rect.ymax))
        along = [(cx - x) * ux + (cy - y) * uy for cx, cy in corners]
        across = [(cx - x) * nx + (cy - y) * ny for cx, cy in corners]
        if not (min(across) <= 0.0 <= max(across)) or max(along) <= 0.0:
            continue  # beside the line, or already left behind
        past = -min(along)
        if best is None or past > best:
            best = past
    return best


def place_of(simulation: Any, agent: int) -> MakeWayPlace:
    """Where ``agent`` is, for a make-way step decided now."""
    a = simulation.world.agents[agent]
    spec, (x, y) = a.spec, a.pose.xy
    heading = spec.path.heading_at(a.path_s)
    back = 0.0
    past = _entrance((x, y), heading, [segment.rect for segment in simulation.spec.single_file_segments])
    if past is not None:
        needed = past + spec.radius + CLEAR_OF_ENTRANCE_M
        if needed >= MIN_BACK_UP_M:
            back = needed
    end = (x - back * math.cos(heading), y - back * math.sin(heading))
    left = (-math.sin(heading), math.cos(heading))
    rooms = []
    for direction in (left, (-left[0], -left[1])):
        hits = [wall.ray_distance(end, direction) for wall in simulation.world.obstacles]
        hits = [hit for hit in hits if hit is not None and hit <= simulation.environment_range]
        rooms.append(min(hits) if hits else None)
    return MakeWayPlace(back, rooms[0], rooms[1], spec.radius, spec.preferred_speed)


def steps_for(side: str, place: MakeWayPlace) -> tuple[tuple[Any, ...], tuple[str, ...]]:
    """The steps of a make-way step to ``side`` for an agent at ``place``, and its flags."""
    from .reply import Sidestep, Step, Turn, Until  # here: reply imports this module

    if side not in SIDES:
        raise ValueError(f"side: one of {SIDES}, got {side!r}")
    steps: list[Any] = []
    flags = [f"make_way:{side}"]
    if place.back_up_m > 0.0:
        steps.append(Step(back_up_m=round(place.back_up_m, 2)))
    wall = place.room_left_m if side == "left" else place.room_right_m
    metres = NO_WALL_SIDESTEP_M if wall is None else wall - place.radius_m - WALL_MARGIN_M
    if metres < MIN_SIDESTEP_M:
        flags.append(f"no_room:{side}")
    else:
        steps.append(Step(
            speed_mps=round(place.usual_speed_mps, 2), turn=Turn(side, SIDESTEP_DEGREES), sidestep=Sidestep(side, round(metres, 2)),
        ))
    steps.append(Step(speed_mps=0.0, until=Until(event=WAIT_UNTIL)))
    return tuple(steps), tuple(flags)


def context_of(simulation: Any, agent: int) -> dict[str, Any]:
    """The :class:`~negsim.resolution.reply.ReplyContext` fields a make-way step needs."""
    return {"make_way": place_of(simulation, agent)}
