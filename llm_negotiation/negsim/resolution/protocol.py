"""The Step 1 encounter protocol (issue #58, RF-3; ``docs/resolution.md``, D3 to D6, D8 and D13).

One **session** puts LLM agents into one case's own run (its source run, on its seed) under one
condition, and records everything they were told and replied:

1. **The trigger** (D4). The run goes on as plain ORCA until, for one of the case's two people,
   all of these hold: it sees the other (RF-17's view: the view cone, the seeing range, nobody
   and no wall in between) or hears them speak to it; the distance between them is shrinking;
   and the scenario predicts a conflict between them (:meth:`Scenario.conflict_predicted`).
   That is the encounter's first decision point.
2. **Who is in the encounter** comes from the scenario (:meth:`Scenario.encounter_members`):
   the two who started it, or more (D11). At most ``max_prompted`` of them are in it (a cost
   cap, D12); the rest stay plain ORCA, and the session records how many were left out.
3. **Decision points** (D5). At the first, every member for whom D4 holds is prompted, all on
   the same world state; a member for whom it does not yet hold (the person ahead, who cannot
   see the one behind) is first prompted when it does. After its first, an agent is prompted
   again only when (a) the conflict still matters (still predicted with someone in the
   encounter, or its plan has ended) and (b) something new happened from its point of view:
   someone in the encounter changed speed or direction noticeably, stopped or started backing
   up (``perceive.changes_since``); someone signalled to it or it heard something; someone came
   into view; its own plan is failing (the closest approach to its partner at the present
   velocities is below the safety distance again, having been clear since it decided); or its
   plan has ended. Guards: only the agent who noticed is prompted, at least ``min_gap_s``
   between two prompts of one agent, at most ``max_decision_points`` per agent, and every
   decision point logs why it fired.
3a. **The stand-off re-ask** (issue #190, RF-70; off by default). With ``standoff_reask_s``, once every
   member who has not arrived has been still (below the scenario's ``deadlock.speed_eps``) that long, each
   is prompted again whatever is predicted (``standoff``), if at least that long has passed since its own
   last prompt; D5's other guards hold. RF-69: two people waiting for each other predict no conflict,
   so (a) above never held and the deadlock window ended the encounter. It must be shorter than that
   window.
4. **Between decision points** the simulator carries out the plans in ``plan_only`` (RF-4's
   driver): ORCA does not steer the encounter's members apart.
5. **The conditions** (D3): *independent*, one decision point per agent, no message, no signal;
   *non-verbal*, signals and movement, up to the cap; *talk*, the same and one message per
   agent per decision point. A signal is seen by whoever sees the agent when it is made. A
   message takes time to say (``speech_words_per_second``) and is heard, when it has been said,
   by everyone within hearing range: an event for each listener. *Silent* (issue #129): no
   signal and no message, as independent, but asked again as non-verbal and talk are.
5a. **The exchange** (issue #129). ``real_time`` (the default, RF-3's): everyone due at a step is
   asked on the same state, and what they signal or say reaches the others as above.
   ``turn_taking`` (the user's design of 2026-11-01): the simulation pauses; those due are asked
   one at a time (``first_asked`` first, then in the encounter's order); a signal or message is
   seen or heard at once, in full, by whoever perceives it; and a member who perceives it, has
   been prompted before and has decision points left is asked next in the same pause, whatever
   the time since its last prompt. Each member is asked at most once per pause; its answer
   reaches the others at their next decision point. Then the plans run.
5b. **Re-asks one at a time** (issue #178, RF-65, the user's design of 2026-12-07; off by default). With
   ``reask_one_at_a_time``, when two or more members are due to be asked *again* (each has been prompted
   before) at the same step, one is asked now (one waiting longest first, then ``reask_first``, then the
   encounter's order) and the others are asked ``reask_delay_s`` later, with the reasons they were due
   for and any new ones, if the conflict still matters for them and they have decision points left.
   So the second sees the first one's new move before choosing. First decision points are unchanged.
5c. **First questions one at a time** (issue #200, RF-74, the user's decision of 2026-12-15, "asking 1 person
   first"; off by default; needs ``reask_one_at_a_time``). With ``first_ask_one_at_a_time``, when two or more
   members are due their *first* decision point at the same step, one is asked now (``reask_first``, then the
   encounter's order) and the others are held for ``reask_delay_s``; a held member is asked when its hold ends
   if D4 still holds for it, recorded with ``deferred_s``. A re-ask due at the step a first question is asked is
   put off as in 5b. So nobody is ever asked on the same state as another.
6. **The end.** The encounter ends when every conflict pair has passed (or one of the pair has
   arrived), when no conflict between members has been predicted for ``no_conflict_end_s``
   (with ``no_conflict_waits_for_plans``, issue #65: and no member's plan is still waiting or
   running), on deadlock, when the run stops on a collision, or at the run's time limit. If every prompted agent has used its decision
   points and has no plan left to carry out while the conflict is still predicted, the
   encounter is **not resolved by the LLM**: it is handed to ORCA (``PlanDriver.release``),
   and what ORCA does after that is in the ``plan_only`` replay, recorded separately.
7. **The debrief** (D8): after the end, one call per agent that made a readable decision, with
   its last prompt, its reply, and every decision it made.

**Prompt history is compact:** every decision point is a fresh request of two messages, and an
earlier decision point reappears only as its lines in WHAT YOU HAVE DONE SO FAR (D2, D7).

**What is recorded** (``as_dict``): when and why each decision point fired, the structured view,
the exact messages sent, every attempt with its raw reply, the parsed reply, the plan given, and
what came of it before the agent's next decision point; the encounter's start, members,
conflict pairs, end and why, the hand-over to ORCA; the debriefs; everything said and
signalled; and the decisions and release in the form a replay reads (``replay.py``), so that
both replays are rebuilt from the record alone (D13).

**Assumptions of this module** (``WORK_LOG-58.md``), none of them sourced:

- an agent's first prompt needs D4 to hold for it, even at the encounter's first decision point;
- a plan with no steps (``[]``, "carry on") never *ends* in D5's sense;
- an unreadable reply (after its retry) uses up a decision point; the agent carries on with its
  plan, or with none (``[]``) if it had none, and its look is dropped so its history shows no
  decision it did not make;
- ORCA takes over as in point 6, which is when "the last decision point" (D6) has played out.
"""

from __future__ import annotations

import math
from dataclasses import asdict, dataclass, field, replace
from datetime import datetime, timezone
from functools import partial
from typing import Any, Mapping, Optional, Sequence

from ..avoidance.simulation import STATUS_COLLISION, STATUS_COMPLETED, STATUS_DEADLOCK
from ..configutil import ConfigError, as_choice, as_number, check_keys
from ..llm.base import LLMClient, Usage
from ..negotiation.protocol import MAX_ATTEMPTS_PER_TURN, request_with_retry
from ..rulegen.protocol import LLMSettings
from .execute import COMPLETED, EXECUTION_RF4, EXECUTIONS, MODE_PLAN_ONLY, RUNNING, WAITING, PlanRun
from .perceive import (
    Exchange, LLMViewSettings, Perceiver, bodies_in, changes_since, footsteps_heard, in_sight, perceiver_for, safety_distance, sees,
    view_in,
)
from .menu import menu_context
from .prompt import CoreTemplate, DebriefTemplate, RenderedPrompt, debrief_messages, render
from .reply import START_AFTER_SECONDS, START_AT_DISTANCE, ParsedReply, ReplyContext, Step, parse_debrief, reply_parser
from .scenario import Scenario
from .view import ALL_CONDITIONS, CONDITION_INDEPENDENT, CONDITION_TALK, SOUND_SIGNALS, TOUCH_SIGNALS

# How a session can end.
SESSION_COMPLETED = "completed"  # an encounter took place and was recorded to its end
SESSION_NO_ENCOUNTER = "no_encounter"  # the trigger never fired: nobody was prompted
SESSION_ABORTED = "aborted"  # the budget guard refused, or the model could not be used
SESSION_OUTCOMES = (SESSION_COMPLETED, SESSION_NO_ENCOUNTER, SESSION_ABORTED)

# How an encounter can end.
END_PASSED = "passed"
END_NO_CONFLICT = "no_conflict"
END_DEADLOCK = "deadlock"
END_TIME_LIMIT = "time_limit"
END_ORCA_TOOK_OVER = "orca_took_over"  # not resolved by the LLM: ORCA took it over
END_COLLISION = "collision"  # the run stopped on a collision (a scenario with on_collision: stop)
END_REASONS = (END_PASSED, END_NO_CONFLICT, END_DEADLOCK, END_TIME_LIMIT, END_ORCA_TOOK_OVER, END_COLLISION)
#: The ends that leave the encounter not resolved by the LLM, whatever is still predicted.
NOT_RESOLVED_ENDS = (END_ORCA_TOOK_OVER, END_DEADLOCK, END_COLLISION)
#: The reason a release names when the protocol hands the encounter to ORCA.
RELEASE_NOT_RESOLVED = "not_resolved_by_llm"

# Why a decision point fired (each logged with the agent it concerns, "reason:agent").
REASON_TRIGGER = "trigger"  # the agent's first prompt: D4 holds for it
REASON_PERCEIVES = "perceives"  # with the trigger: whom it sees or hears
REASON_HEARD = "heard"
REASON_SIGNALLED = "signalled"
REASON_CAME_INTO_VIEW = "came_into_view"
REASON_PLAN_FAILING = "plan_failing"
REASON_PLAN_ENDED = "plan_ended"
REASON_STANDOFF = "standoff"  # issue #190: every member still for ``standoff_reask_s``, whatever is predicted
REASON_OTHER = "other_"  # prefix of a change of someone in the encounter: other_stopped, other_moved_left, ...

_EPS = 1e-9

# How the members of an encounter take in each other's signals and words (issue #129).
EXCHANGE_REAL_TIME = "real_time"  # RF-3's: asked on the same state; a message takes time to say
EXCHANGE_TURN_TAKING = "turn_taking"  # the user's design of 2026-11-01: a pause, one at a time
EXCHANGES = (EXCHANGE_REAL_TIME, EXCHANGE_TURN_TAKING)
#: Issue #129: how much later each turn of a paused exchange looks than the one before it, so that
#: what one turn signals or says falls inside the next turn's look and after the earlier turns'
#: own looks (``perceive``: a look shows what came after the agent's last look). Not simulated time.
_TURN_S = 1e-6


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


# --- settings -------------------------------------------------------------------------------------


@dataclass(frozen=True)
class ProtocolSettings:
    """The protocol's numbers (``docs/parameters.md``, section 8.6, says which are placeholders)."""

    max_decision_points: int = 3  # D5
    min_gap_s: float = 1.0  # D5
    no_conflict_end_s: float = 1.0  # [placeholder]
    max_prompted: Optional[int] = None  # the cap on prompted people per encounter (D11, D12); None: no cap
    speech_words_per_second: float = 2.5  # [placeholder]
    execution: str = EXECUTION_RF4  # issue #64: how a plan is carried out (execute.EXECUTIONS)
    #: Issue #65: the encounter does not end on ``no_conflict`` while a member's plan is still
    #: waiting or running (RF-9: 3 of 16 such sessions collided afterwards, nobody asked again).
    no_conflict_waits_for_plans: bool = False
    #: Issue #110 (the user's decision, 2026-10-28): in ``plan_only``, ORCA still keeps apart two
    #: members of one group (the run's ``group``: people walking together), and plans alone decide
    #: only between members of different groups. RF-32's pilot lost 3 of 8 sessions to friends
    #: walking into each other before they met anyone.
    orca_within_groups: bool = False
    #: Issue #115 (the user's decision, 2026-10-28): a reply's ``at_distance_m`` (a start or an until)
    #: is checked against the distance to the agent's partner, the person the plan is carried out
    #: against (``execute``, ``_within``), not against ``View.meeting_distance_m`` (the time-to-meet
    #: person, else the nearest person in view). With two people both are the same person; in a group
    #: the nearest can be a friend walking just ahead. RF-34's pilot lost 5 of 83 decision points so.
    distance_to_partner: bool = False
    #: Issue #129 (the user's decision, 2026-11-01): how signals and words are taken in (``EXCHANGES``).
    exchange: str = EXCHANGE_REAL_TIME
    #: Issue #129 (the user's decision, 2026-11-02): in a paused exchange, everyone in the encounter
    #: hears what is said, whatever the distance; people outside it still within D2's hearing range.
    #: In RF-40's mock, 56 of 113 messages said in a pause, often 9 to 10 m apart, were heard by nobody.
    always_heard: bool = False
    #: Issue #178 (RF-65, the user's design of 2026-12-07): point 5b. RF-62's pavement dance: both people,
    #: asked again at the same step on the same state, changed side together (0.68 of the time).
    reask_one_at_a_time: bool = False
    reask_delay_s: float = 1.0  # the user's choice: D5's least gap
    #: Issue #190 (RF-70; off by default): point 3a. RF-69: in 12 of 48 deadlocks both stood still waiting for the
    #: other, no conflict was predicted at zero speed, and nobody was asked again before the deadlock window.
    standoff_reask_s: Optional[float] = None
    #: Issue #200 (RF-74, the user's decision of 2026-12-15; off by default): point 5c. RF-73: both people asked
    #: their first question at the same moment gave way together in 60 of 128 meetings.
    first_ask_one_at_a_time: bool = False

    KEYS = (
        "max_decision_points", "min_gap_s", "no_conflict_end_s", "max_prompted", "speech_words_per_second", "execution",
        "no_conflict_waits_for_plans", "orca_within_groups", "distance_to_partner", "exchange", "always_heard",
        "reask_one_at_a_time", "reask_delay_s", "standoff_reask_s", "first_ask_one_at_a_time",
    )

    def __post_init__(self) -> None:
        if self.max_decision_points < 1:
            raise ConfigError("protocol.max_decision_points: at least 1")
        if self.max_prompted is not None and (isinstance(self.max_prompted, bool) or not isinstance(self.max_prompted, int) or self.max_prompted < 2):
            raise ConfigError(f"protocol.max_prompted: a whole number of at least 2, or null, got {self.max_prompted!r}")
        if self.speech_words_per_second <= 0.0:
            raise ConfigError("protocol.speech_words_per_second: more than 0")
        if self.execution not in EXECUTIONS:
            raise ConfigError(f"protocol.execution: one of {EXECUTIONS}, got {self.execution!r}")
        if not isinstance(self.no_conflict_waits_for_plans, bool):
            raise ConfigError(f"protocol.no_conflict_waits_for_plans: true or false, got {self.no_conflict_waits_for_plans!r}")
        if not isinstance(self.orca_within_groups, bool):
            raise ConfigError(f"protocol.orca_within_groups: true or false, got {self.orca_within_groups!r}")
        if not isinstance(self.distance_to_partner, bool):
            raise ConfigError(f"protocol.distance_to_partner: true or false, got {self.distance_to_partner!r}")
        if self.exchange not in EXCHANGES:
            raise ConfigError(f"protocol.exchange: one of {EXCHANGES}, got {self.exchange!r}")
        if not isinstance(self.always_heard, bool):
            raise ConfigError(f"protocol.always_heard: true or false, got {self.always_heard!r}")
        if self.always_heard and self.exchange != EXCHANGE_TURN_TAKING:
            raise ConfigError("protocol.always_heard: only for protocol.exchange turn_taking (issue #129)")
        if not isinstance(self.reask_one_at_a_time, bool):
            raise ConfigError(f"protocol.reask_one_at_a_time: true or false, got {self.reask_one_at_a_time!r}")
        if self.reask_delay_s <= 0.0:
            raise ConfigError("protocol.reask_delay_s: more than 0")
        if self.standoff_reask_s is not None and (isinstance(self.standoff_reask_s, bool) or not isinstance(self.standoff_reask_s, (int, float))
                                                  or not self.standoff_reask_s > 0.0):
            raise ConfigError(f"protocol.standoff_reask_s: more than 0 seconds, or null, got {self.standoff_reask_s!r}")
        if not isinstance(self.first_ask_one_at_a_time, bool):
            raise ConfigError(f"protocol.first_ask_one_at_a_time: true or false, got {self.first_ask_one_at_a_time!r}")
        if self.first_ask_one_at_a_time and not self.reask_one_at_a_time:
            raise ConfigError("protocol.first_ask_one_at_a_time: only with protocol.reask_one_at_a_time (issue #200)")

    @classmethod
    def from_mapping(cls, raw: Any, where: str = "protocol") -> "ProtocolSettings":
        block = check_keys(raw or {}, where, (), cls.KEYS)
        default = cls()
        return cls(
            max_decision_points=int(as_number(block.get("max_decision_points", default.max_decision_points), f"{where}.max_decision_points", minimum=1)),
            min_gap_s=as_number(block.get("min_gap_s", default.min_gap_s), f"{where}.min_gap_s", minimum=0.0),
            no_conflict_end_s=as_number(block.get("no_conflict_end_s", default.no_conflict_end_s), f"{where}.no_conflict_end_s", minimum=0.0),
            max_prompted=block.get("max_prompted", default.max_prompted),
            speech_words_per_second=as_number(block.get("speech_words_per_second", default.speech_words_per_second), f"{where}.speech_words_per_second", minimum=0.0, strict_minimum=True),
            execution=as_choice(block.get("execution", default.execution), f"{where}.execution", EXECUTIONS),
            no_conflict_waits_for_plans=block.get("no_conflict_waits_for_plans", default.no_conflict_waits_for_plans),
            orca_within_groups=block.get("orca_within_groups", default.orca_within_groups),
            distance_to_partner=block.get("distance_to_partner", default.distance_to_partner),
            exchange=as_choice(block.get("exchange", default.exchange), f"{where}.exchange", EXCHANGES),
            always_heard=block.get("always_heard", default.always_heard),
            reask_one_at_a_time=block.get("reask_one_at_a_time", default.reask_one_at_a_time),
            reask_delay_s=as_number(block.get("reask_delay_s", default.reask_delay_s), f"{where}.reask_delay_s", minimum=0.0, strict_minimum=True),
            standoff_reask_s=(None if block.get("standoff_reask_s") is None else
                              as_number(block["standoff_reask_s"], f"{where}.standoff_reask_s", minimum=0.0, strict_minimum=True)),
            first_ask_one_at_a_time=block.get("first_ask_one_at_a_time", default.first_ask_one_at_a_time),
        )

    def decision_points_for(self, condition: str) -> int:
        """At most this many decision points per agent in ``condition`` (D3)."""
        return 1 if condition == CONDITION_INDEPENDENT else self.max_decision_points

    def as_dict(self) -> dict[str, Any]:
        described = asdict(self)
        if self.execution == EXECUTION_RF4:  # issue #64: named only when not the default, so older records read as before
            del described["execution"]
        if not self.no_conflict_waits_for_plans:  # issue #65: likewise
            del described["no_conflict_waits_for_plans"]
        if not self.orca_within_groups:  # issue #110: likewise
            del described["orca_within_groups"]
        if not self.distance_to_partner:  # issue #115: likewise
            del described["distance_to_partner"]
        if self.exchange == EXCHANGE_REAL_TIME:  # issue #129: likewise
            del described["exchange"]
        if not self.always_heard:  # issue #129: likewise
            del described["always_heard"]
        if not self.reask_one_at_a_time:  # issue #178: likewise, with its delay
            del described["reask_one_at_a_time"], described["reask_delay_s"]
        if self.standoff_reask_s is None:  # issue #190: likewise
            del described["standoff_reask_s"]
        if not self.first_ask_one_at_a_time:  # issue #200: likewise
            del described["first_ask_one_at_a_time"]
        return described

    @property
    def turn_taking(self) -> bool:
        return self.exchange == EXCHANGE_TURN_TAKING


# --- coding a plan mechanically (task 9) ----------------------------------------------------------


def code_plan(steps: Sequence[Step], current_speed_mps: float) -> dict[str, Any]:
    """A plan coded mechanically: the side of its turns (and sidesteps), whether it slows (a speed below the
    current one, as the agent was told it: to 0.01 m/s, issue #64), stops, or backs up, and when
    it starts."""
    told = round(current_speed_mps, 2)  # issue #64: 1.3 against 1.30005 is not slowing down
    sides = {step.turn.to for step in steps if step.turn is not None and step.turn.degrees > 0.0}
    sides |= {step.sidestep.to for step in steps if step.sidestep is not None}  # resolve_v8 (issue #101)
    start = steps[0].start if steps else None
    return {
        "carry_on": not steps,
        "n_steps": len(steps),
        "side": "none" if not sides else sides.pop() if len(sides) == 1 else "both",
        "slowed": any(step.speed_mps is not None and step.speed_mps < told - _EPS for step in steps),
        "stopped": any(step.speed_mps == 0.0 for step in steps),
        "backed_up": any(step.back_up_m is not None for step in steps),
        "start_distance_m": start.value if start is not None and start.kind == START_AT_DISTANCE else None,
        "start_after_s": start.value if start is not None and start.kind == START_AFTER_SECONDS else None,
    }


# --- one agent across the encounter ---------------------------------------------------------------


@dataclass
class _Member:
    agent_id: int
    slot: int  # its place in the encounter's member list
    partner: Optional[int] = None
    perceiver: Optional[Perceiver] = None
    prompts: int = 0
    last_prompt_s: float = -math.inf
    #: The driver decision behind each of the perceiver's decisions, in order.
    driver_decisions: list[int] = field(default_factory=list)
    replies: list[ParsedReply] = field(default_factory=list)
    last_prompt: Optional[RenderedPrompt] = None  # of its last readable decision
    last_raw: Optional[str] = None
    clear_since_decision: bool = False
    ended_noticed: int = 0  # how many of its plans' ends it has been prompted for
    smallest_gap_m: float = math.inf  # since its last decision point
    open_record: Optional[dict[str, Any]] = None  # its latest decision point, until what came of it is known
    #: Issue #178 (point 5b): when it was put off, the time it is due, and the reasons it was due for.
    deferred_at_s: Optional[float] = None
    deferred_until_s: float = math.inf
    deferred_reasons: list[str] = field(default_factory=list)


# --- one session ----------------------------------------------------------------------------------


class EncounterSession:
    """One session: an encounter in one case's run, under one condition.

    ``simulation`` is the case's source run, built and not yet stepped (``simulation_for``);
    ``pair`` the case's two people, who can start the encounter. ``people`` gives each agent's
    ``age``, ``gender`` and ``errand`` (the design's two people; anyone else has none), and
    ``show_age``/``show_gender`` are the visibility switches. ``factors`` are the session's core
    and situational factors (RF-5, :class:`~negsim.resolution.factors.SessionFactors`): their lines
    go into every view. ``pairwise`` are its pairwise perception factors (RF-6,
    :class:`~negsim.resolution.pairwise.PairwiseFactors`): each agent's view gets only its own
    lines, under the people it sees. ``labels`` go with every request, as its metadata (never sent
    to a provider).
    """

    def __init__(
        self,
        simulation: Any,
        pair: Sequence[int],
        scenario: Scenario,
        condition: str,
        client: LLMClient,
        llm: LLMSettings,
        settings: Optional[ProtocolSettings] = None,
        view_settings: Optional[LLMViewSettings] = None,
        core: Optional[CoreTemplate] = None,
        debrief: Optional[DebriefTemplate] = None,
        people: Optional[Mapping[Any, Mapping[str, Any]]] = None,
        show_age: bool = True,
        show_gender: bool = True,
        labels: Optional[Mapping[str, Any]] = None,
        factors: Optional[Any] = None,
        pairwise: Optional[Any] = None,
        first_asked: Optional[int] = None,
        reask_first: Optional[int] = None,
    ):
        if condition not in ALL_CONDITIONS:
            raise ConfigError(f"condition: one of {ALL_CONDITIONS}, got {condition!r}")
        if simulation.plans is not None or simulation.world.step_index != 0:
            raise ValueError("the session needs its case's run fresh: built, not stepped, with no plan driver")
        self.sim, self.pair, self.scenario, self.condition = simulation, tuple(int(a) for a in pair), scenario, condition
        self.client, self.llm = client, llm
        self.settings = settings or ProtocolSettings()
        self.view_settings = view_settings or LLMViewSettings.load()
        from .prompt import default_core

        # resolve_v3 when the session has factor lines (issue #61), as the experiment layer chooses
        self.core = core or CoreTemplate.load(default_core(factors is not None or pairwise is not None))
        self.debrief_template = debrief or DebriefTemplate.load()
        self.people, self.show_age, self.show_gender = people, show_age, show_gender
        self.factors, self.pairwise = factors, pairwise
        self.labels = dict(labels or {})
        self.max_dp = self.settings.decision_points_for(condition)
        if first_asked is not None and not self.settings.turn_taking:
            raise ConfigError("first_asked: only for protocol.exchange turn_taking (issue #129)")
        if first_asked is not None and int(first_asked) not in self.pair:
            raise ConfigError(f"first_asked: one of the case's two people {self.pair}, got {first_asked!r}")
        #: Issue #129: who is asked first in a paused exchange (the experiment counterbalances it).
        self.first_asked = None if first_asked is None else int(first_asked)
        if reask_first is not None and not self.settings.reask_one_at_a_time:
            raise ConfigError("reask_first: only for protocol.reask_one_at_a_time (issue #178)")
        if reask_first is not None and int(reask_first) not in self.pair:
            raise ConfigError(f"reask_first: one of the case's two people {self.pair}, got {reask_first!r}")
        #: Issue #178: who is asked first when two are due again at once (the experiment draws it).
        self.reask_first = None if reask_first is None else int(reask_first)

        self.outcome: Optional[str] = None
        self.error: Optional[str] = None
        self.run: Optional[PlanRun] = None
        self.exchange = Exchange(self.view_settings)
        self.members: dict[int, _Member] = {}
        self.order: list[int] = []
        self.left_out: list[int] = []
        self.pairs: list[tuple[int, int]] = []
        self.trigger: Optional[dict[str, Any]] = None
        self.end: Optional[dict[str, Any]] = None
        self.release: Optional[dict[str, Any]] = None
        self.decision_points: list[dict[str, Any]] = []
        self.debriefs: list[dict[str, Any]] = []
        self._pending_speech: list[tuple[float, int, str]] = []
        self._last_conflict_s = -math.inf
        self._not_prompted_after_release: set[int] = set()
        self._waited: dict[int, tuple[int, float]] = {}  # issue #178: agent -> (step, seconds it was put off)
        #: Issue #200: members held back from their first decision point: agent -> (held since, held until).
        self._first_held: dict[int, tuple[float, float]] = {}
        #: Issue #190: since when every encounter member who has not arrived has been still (None: someone moves).
        self._still_since: Optional[float] = None
        standoff = self.settings.standoff_reask_s
        if standoff is not None and standoff >= simulation.spec.deadlock.window_s - _EPS:
            raise ConfigError(f"protocol.standoff_reask_s ({standoff} s) must be shorter than the scenario's deadlock window "
                              f"({simulation.spec.deadlock.window_s} s), or the encounter ends before anyone is asked")

    # --- the run ----------------------------------------------------------------------------

    @property
    def _finished(self) -> bool:
        sim = self.sim
        return sim.status is not None or sim.world.step_index >= sim.spec.max_steps

    def run_session(self) -> str:
        """Run the session to its end, debrief, and return its outcome. A refusal of the budget
        guard, or a model that cannot be used, is recorded as ``aborted`` and raised."""
        try:
            if not self._find_trigger():
                self.outcome = SESSION_NO_ENCOUNTER
                self.end = self._end_record(self._run_end_reason() or END_TIME_LIMIT)
                return self.outcome
            self._encounter()
            self._debrief()
        except _Stopped as stopped:
            self.outcome, self.error = SESSION_ABORTED, f"{type(stopped.cause).__name__}: {stopped.cause}"
            raise stopped.cause
        self.outcome = SESSION_COMPLETED
        return self.outcome

    def _find_trigger(self) -> bool:
        while not self._finished:
            for observer, other in self.scenario.trigger_pairs(self.sim, self.pair):
                if self._d4(observer, other):
                    self._start(observer, other)
                    return True
            self.sim.step()
        return False

    def _start(self, observer: int, other: int) -> None:
        sim = self.sim
        members = [int(m) for m in self.scenario.encounter_members(sim, observer, other)]
        if members[:2] != [observer, other] or len(set(members)) != len(members):
            raise ValueError(f"{type(self.scenario).__name__}.encounter_members must list the two who started it first, once each")
        cap = self.settings.max_prompted
        if cap is not None and len(members) > cap:
            members, self.left_out = members[:cap], members[cap:]
        self.order = members
        self.members = {agent: _Member(agent, slot) for slot, agent in enumerate(members)}
        self.pairs = [tuple(pair) for pair in self.scenario.conflict_pairs(sim, members, observer, other)]
        if not self.pairs or self.pairs[0] != (observer, other) or any(not set(pair) <= set(members) for pair in self.pairs):
            raise ValueError(f"{type(self.scenario).__name__}.conflict_pairs must list the two who started it first, then pairs of members")
        self.trigger = {"step": sim.world.step_index, "time_s": round(sim.world.time, 6), "agent_id": observer, "other_id": other}
        self.run = PlanRun(sim, MODE_PLAN_ONLY, self.scenario, members, self.settings.execution, self.settings.orca_within_groups)
        self._last_conflict_s = sim.world.time

    def _encounter(self) -> None:
        sim = self.sim
        while True:
            self._deliver_speech()
            reason = self._end_reason()
            if reason is not None:
                break
            due = []
            for agent in self.order:
                member = self.members[agent]
                if sim.world.agents[agent].done:
                    continue
                if member.prompts == 0:
                    partner = self._first_partner(agent)
                    if partner is not None:
                        due.append((agent, partner, [REASON_TRIGGER, f"{REASON_PERCEIVES}:{partner}"]))
                elif member.prompts < self.max_dp and sim.world.time - member.last_prompt_s >= self.settings.min_gap_s - _EPS:
                    reasons = self._d5(member)
                    if reasons:
                        due.append((agent, member.partner, reasons))
            if self.settings.first_ask_one_at_a_time and self.run.driver.released_step is None:
                due = self._one_first_at_a_time(due)
            if self.settings.reask_one_at_a_time and self.run.driver.released_step is None:
                due = self._one_reask_at_a_time(due)
            if due and self.run.driver.released_step is not None:
                # Issue #119: the driver has already handed the encounter to ORCA (every pair walking
                # opposite ways has passed, with orca_within_groups), while a conflict pair of one
                # group (passing_crowd lists them) keeps the encounter open. No plan can be given
                # after a release, so nobody is prompted; who would have been is recorded.
                self._not_prompted_after_release.update(agent for agent, _, _ in due)
            elif due and self.settings.turn_taking:
                self._paused_exchange(due)
            elif due:
                self._decision_point(due)
            if self._llm_done() and self._conflict_now() and self.run.driver.active:
                self.run.release(RELEASE_NOT_RESOLVED)
                self.release = {"step": sim.world.step_index, "reason": RELEASE_NOT_RESOLVED}
                reason = END_ORCA_TOOK_OVER
                break
            sim.step()
            self._after_step()
        self.end = self._end_record(reason)
        for member in self.members.values():
            self._close(member, reason)

    def _one_first_at_a_time(self, due: list[tuple[int, int, list[str]]]) -> list[tuple[int, int, list[str]]]:
        """Issue #200, point 5c: of the members due their first decision point at this step, ask one; hold the
        others for ``reask_delay_s``. A held member is due again only while D4 holds for it (``_first_partner``),
        so it is asked when its hold ends if it still matters. Re-asks pass through."""
        now = self.sim.world.time
        firsts = [entry for entry in due if self.members[entry[0]].prompts == 0]
        others = [entry for entry in due if self.members[entry[0]].prompts > 0]
        ready = [entry for entry in firsts if now >= self._first_held.get(entry[0], (now, -math.inf))[1] - _EPS]
        if not ready:
            return others
        chosen = min(ready, key=lambda entry: (entry[0] != self.reask_first, self.order.index(entry[0])))
        for agent, _, _ in ready:
            if agent != chosen[0]:
                since = self._first_held.get(agent, (now, 0.0))[0]
                self._first_held[agent] = (since, now + self.settings.reask_delay_s)
        held = self._first_held.pop(chosen[0], None)
        if held is not None:  # recorded on its decision point as ``deferred_s``
            self._waited[chosen[0]] = (self.sim.world.step_index, round(now - held[0], 6))
        for agent, _, reasons in others:  # a re-ask due now waits too (point 5b's hold), so nobody shares the step
            member = self.members[agent]
            if member.deferred_at_s is None:
                member.deferred_at_s = now
            member.deferred_until_s = max(member.deferred_until_s if member.deferred_until_s != math.inf else now,
                                          now + self.settings.reask_delay_s)
            member.deferred_reasons = list(dict.fromkeys([*member.deferred_reasons, *reasons]))
        return [chosen]

    def _one_reask_at_a_time(self, due: list[tuple[int, int, list[str]]]) -> list[tuple[int, int, list[str]]]:
        """Issue #178, point 5b: of the members due to be asked again at this step, and those put off
        whose time has come, ask one; put the others off by ``reask_delay_s``. First prompts are kept."""
        now = self.sim.world.time
        firsts = [entry for entry in due if self.members[entry[0]].prompts == 0]
        reasks: dict[int, tuple[int, int, list[str]]] = {}
        for agent, partner, reasons in due:
            member = self.members[agent]
            if member.prompts == 0:
                continue
            if member.deferred_at_s is not None and now < member.deferred_until_s - _EPS:  # still waiting
                member.deferred_reasons = list(dict.fromkeys([*member.deferred_reasons, *reasons]))
                continue
            reasks[agent] = (agent, partner, reasons)
        for agent in self.order:
            member = self.members[agent]
            if member.deferred_at_s is None or now < member.deferred_until_s - _EPS:
                continue
            still = (member.prompts < self.max_dp and not self.sim.world.agents[agent].done
                     and (self._plan_ended(member) or self._standoff_due(member) or self._conflict_with_others(agent)))
            if not still:  # the conflict no longer matters for it, or it has no decision point left
                member.deferred_at_s, member.deferred_until_s, member.deferred_reasons = None, math.inf, []
                reasks.pop(agent, None)
                continue
            fresh = reasks[agent][2] if agent in reasks else []
            reasks[agent] = (agent, member.partner, list(dict.fromkeys([*member.deferred_reasons, *fresh])))
        if not reasks:
            return firsts

        def rank(agent: int) -> tuple[float, bool, int]:
            member = self.members[agent]
            waited = member.deferred_at_s if member.deferred_at_s is not None else math.inf
            return (waited, agent != self.reask_first, self.order.index(agent))

        chosen = min(reasks, key=rank)
        for agent, (_, _, reasons) in reasks.items():
            member = self.members[agent]
            if agent == chosen:
                continue
            if member.deferred_at_s is None:
                member.deferred_at_s = now
            member.deferred_until_s = now + self.settings.reask_delay_s
            member.deferred_reasons = list(reasons)
        member = self.members[chosen]
        if member.deferred_at_s is not None:  # recorded on its decision point as ``deferred_s``
            self._waited[chosen] = (self.sim.world.step_index, round(now - member.deferred_at_s, 6))
        member.deferred_at_s, member.deferred_until_s, member.deferred_reasons = None, math.inf, []
        return [*firsts, reasks[chosen]]

    # --- D4 and D5 --------------------------------------------------------------------------

    def _bodies(self) -> tuple[list[Any], dict[int, Any]]:
        bodies = bodies_in(self.sim)
        return bodies, {body.agent_id: body for body in bodies}

    def _heard_from(self, listener: int, speaker: int, since_s: float) -> bool:
        """Whether ``listener`` heard ``speaker`` say something, or (issue #201) heard or felt a signal of theirs."""
        now = self.sim.world.time + _EPS
        return any(
            said.speaker_id == speaker and listener in said.heard_by and since_s < said.time_s <= now
            for said in self.exchange.utterances
        ) or any(
            made.signaller_id == speaker and (listener in made.heard_by or listener in made.felt_by) and since_s < made.time_s <= now
            for made in self.exchange.signals
        )

    def _d4(self, observer: int, other: int, since_s: float = -math.inf) -> bool:
        """D4 for ``observer`` toward ``other``: perceives them, the distance shrinks, a conflict is predicted."""
        agents = self.sim.world.agents
        if agents[observer].done or agents[other].done:
            return False
        bodies, by_id = self._bodies()
        me, them = by_id[observer], by_id[other]
        if not (sees(me, them, bodies, self.sim.world.obstacles, self.view_settings) or self._heard_from(observer, other, since_s)
                or footsteps_heard(me, them, self.view_settings, self.exchange.hearing_m(observer)) is not None):  # issue #77
            return False
        rx, ry = them.position[0] - me.position[0], them.position[1] - me.position[1]
        vx, vy = them.velocity[0] - me.velocity[0], them.velocity[1] - me.velocity[1]
        if rx * vx + ry * vy >= 0.0:  # the distance is not shrinking
            return False
        return self.scenario.conflict_predicted(self.sim, observer, other)

    def _first_partner(self, agent: int) -> Optional[int]:
        """The nearest member for whom D4 holds, if any (ties by agent id)."""
        since = self.trigger["time_s"] - _EPS
        here = self.sim.world.agents[agent].pose.xy
        found = [
            (math.dist(here, self.sim.world.agents[other].pose.xy), other)
            for other in self.order if other != agent and self._d4(agent, other, since)
        ]
        return min(found)[1] if found else None

    def _conflict_with_others(self, agent: int) -> bool:
        return any(self.scenario.conflict_predicted(self.sim, agent, other) for other in self.order if other != agent)

    def _conflict_now(self) -> bool:
        return any(self.scenario.conflict_predicted(self.sim, p, q) for k, p in enumerate(self.order) for q in self.order[k + 1:])

    def _plan_of(self, member: _Member) -> Any:
        return self.run.driver.plans.get(member.agent_id)

    def _plan_ended(self, member: _Member) -> bool:
        """Its latest plan had steps and has been carried out, and it has not been asked since."""
        plan = self._plan_of(member)
        ended = plan is not None and plan.steps and plan.state == COMPLETED
        return bool(ended) and member.ended_noticed < plan.decision_point

    def _d5(self, member: _Member) -> list[str]:
        """Why ``member`` is to be prompted again (D5), or nothing."""
        if self.max_dp <= 1:
            return []
        ended = self._plan_ended(member)
        standoff = self._standoff_due(member)
        if not (ended or standoff or self._conflict_with_others(member.agent_id)):
            return []
        sim, settings = self.sim, self.view_settings
        agent = member.agent_id
        last = member.perceiver.looks[-1] if member.perceiver.looks else None
        since = last.time_s if last is not None else self.trigger["time_s"] - _EPS
        reasons: list[str] = []
        bodies, by_id = self._bodies()
        observer = by_id[agent]
        visible = in_sight(observer, bodies, sim.world.obstacles, settings)
        seen_then = {} if last is None else last.seen
        for body in visible:
            other = body.agent_id
            if other not in seen_then:
                reasons.append(f"{REASON_CAME_INTO_VIEW}:{other}")
            elif other in self.members:
                reasons += [f"{REASON_OTHER}{change}:{other}" for change in changes_since(seen_then[other], body, observer.facing_rad, settings)]
        for made in self.exchange.signals:
            if made.signaller_id != agent and made.reaches(agent) and since < made.time_s <= sim.world.time + _EPS:  # seen, or heard or felt (issue #201)
                reasons.append(f"{REASON_SIGNALLED}:{made.signaller_id}")
        for said in self.exchange.utterances:
            if said.speaker_id != agent and agent in said.heard_by and since < said.time_s <= sim.world.time + _EPS:
                reasons.append(f"{REASON_HEARD}:{said.speaker_id}")
        if member.clear_since_decision and self._failing(member):
            reasons.append(REASON_PLAN_FAILING)
        if ended:
            reasons.append(REASON_PLAN_ENDED)
        if standoff:
            reasons.append(REASON_STANDOFF)
        return list(dict.fromkeys(reasons))

    def _standoff_due(self, member: _Member) -> bool:
        """Issue #190, point 3a: every member who has not arrived has been still for ``standoff_reask_s``, and so long
        since this member was last asked. Off (False) unless the option is set."""
        wait = self.settings.standoff_reask_s
        if wait is None or self._still_since is None:
            return False
        now = self.sim.world.time
        return now - self._still_since >= wait - _EPS and now - member.last_prompt_s >= wait - _EPS

    def _failing(self, member: _Member) -> bool:
        """The closest approach to its partner at the present velocities is below the safety distance."""
        agents = self.sim.world.agents
        if member.partner is None or agents[member.partner].done:
            return False
        a, b = agents[member.agent_id], agents[member.partner]
        rx, ry = b.pose.x - a.pose.x, b.pose.y - a.pose.y
        vx, vy = b.velocity[0] - a.velocity[0], b.velocity[1] - a.velocity[1]
        v2 = vx * vx + vy * vy
        if v2 <= 0.0:
            return False
        t = -(rx * vx + ry * vy) / v2
        if t <= 0.0:
            return False
        return math.hypot(rx + vx * t, ry + vy * t) < safety_distance(self.sim, member.agent_id, member.partner)

    def _llm_done(self) -> bool:
        """Every prompted member has used its decision points and has no plan left to carry out."""
        prompted = [member for member in self.members.values() if member.prompts > 0]
        if not prompted:
            return False
        for member in prompted:
            plan = self._plan_of(member)
            if member.prompts < self.max_dp and not self.sim.world.agents[member.agent_id].done:
                return False
            if plan is not None and plan.state in (WAITING, RUNNING):
                return False
        return True

    # --- one decision point -----------------------------------------------------------------

    def _decision_point(self, due: Sequence[tuple[int, int, list[str]]]) -> None:
        """Prompt every agent in ``due`` on the same world state, then carry out their replies."""
        sim = self.sim
        now, step = sim.world.time, sim.world.step_index
        asked = []
        for agent, partner, reasons in due:
            member = self.members[agent]
            try:
                view, prompt, reply = self._ask(member, partner, step)
            except Exception as exc:  # refused before anything was sent for this agent
                self._keep_unapplied(asked, now, step)
                raise _Stopped(exc) from exc
            asked.append((member, partner, reasons, view, prompt, reply))
            if reply.stopped is not None:
                self._keep_unapplied(asked, now, step)
                raise _Stopped(reply.stopped)
        bodies, by_id = self._bodies()
        for member, partner, reasons, view, prompt, reply in asked:
            self._apply(member, reasons, view, prompt, reply, now, step, bodies, by_id)

    def _paused_exchange(self, due: Sequence[tuple[int, int, list[str]]]) -> None:
        """Issue #129, ``turn_taking``: the simulation does not step while those due are asked one
        at a time, each reply carried out (given to the driver) and what it signals or says made
        at once; a member who perceives that, has been prompted before and has decision points
        left is asked next, at most once per pause (point 5a)."""
        sim = self.sim
        now, step = sim.world.time, sim.world.step_index
        first = self.first_asked
        queue = [list(entry) for entry in sorted(due, key=lambda entry: (entry[0] != first, self.order.index(entry[0])))]
        asked: set[int] = set()
        turn = 0
        while queue:
            agent, partner, reasons = queue.pop(0)
            member = self.members[agent]
            look = now + turn * _TURN_S
            try:
                view, prompt, reply = self._ask(member, partner, step, look)
            except Exception as exc:  # refused before anything was sent for this agent
                raise _Stopped(exc) from exc
            if reply.stopped is not None:
                self._keep_unapplied([(member, partner, reasons, view, prompt, reply)], now, step)
                raise _Stopped(reply.stopped)
            bodies, by_id = self._bodies()
            signal, said = self._apply(member, reasons, view, prompt, reply, now, step, bodies, by_id, made_at=look)
            self.decision_points[-1]["turn"] = turn  # issue #129: its place in the pause (0: asked first)
            asked.add(agent)
            turn += 1
            for other in self.order:
                why = []
                if signal is not None and signal.reaches(other):  # seen, or heard or felt (issue #201)
                    why.append(f"{REASON_SIGNALLED}:{agent}")
                if said is not None and other in said.heard_by:
                    why.append(f"{REASON_HEARD}:{agent}")
                if not why or other == agent or other in asked:
                    continue
                queued = next((entry for entry in queue if entry[0] == other), None)
                if queued is not None:
                    queued[2] = list(dict.fromkeys([*queued[2], *why]))
                    continue
                listener = self.members[other]
                if listener.prompts == 0 or listener.prompts >= self.max_dp or sim.world.agents[other].done:
                    continue  # an agent's first prompt is D4's (an assumption, issue #129)
                queue.append([other, listener.partner, why])

    def _ask(self, member: _Member, partner: int, step: int, look_time_s: Optional[float] = None) -> tuple[Any, RenderedPrompt, Any]:
        """Build ``member``'s view and prompt, and send it (with its retry). ``look_time_s``: a
        turn of a paused exchange (issue #129)."""
        sim = self.sim
        agent = member.agent_id
        if member.perceiver is None:
            member.partner = partner
            member.perceiver = perceiver_for(
                sim, agent, partner, self.scenario, self.view_settings, self.core,
                people=self.people, show_age=self.show_age, show_gender=self.show_gender, since_s=self.trigger["time_s"] - _EPS,
            )
        outcomes = self.run.driver.outcomes(agent)
        when = {} if look_time_s is None else {"look_time_s": look_time_s}
        view = view_in(sim, member.perceiver, self.exchange, outcomes=[outcomes[k] for k in member.driver_decisions], **self._factor_lines(agent), **when)
        prompt = render(view, self.condition, self.scenario, self.core)
        context = ReplyContext.of(
            view, self.condition, self.scenario.events, self.core.later_step_start,
            self.core.until_at_distance, self.core.until_event_as_object, self.core.sidestep,
        )
        if self.settings.distance_to_partner:
            context = replace(context, distance_m=self._partner_distance(member, context.distance_m))
        if self.core.signals != context.signals:  # issue #201: a template that lists more signals
            context = replace(context, signals=self.core.signals)
        menu = self.core.menu
        if menu is not None:  # issue #136: the reply names an option, turned into steps for this agent now
            context = replace(context, menu=menu, **menu_context(sim, agent, frame=self.core.walls is not None))
        if self.core.make_way:  # issue #199: a make-way step is turned into steps for this agent now
            from .make_way import context_of as make_way_context

            context = replace(context, **make_way_context(sim, agent))
        metadata = {
            **self.labels, "kind": "decision", "agent_id": agent, "agent_slot": member.slot,
            "decision_point": member.prompts + 1, "step": step,
        }
        reply = request_with_retry(
            self.client, [dict(m) for m in prompt.messages], self.llm.model, self.llm.temperature, self.llm.max_tokens,
            self.llm.thinking, metadata, reply_parser(context), self.core.retry(self.condition),
        )
        return view, prompt, reply

    def _apply(self, member, reasons, view, prompt, reply, now, step, bodies, by_id, made_at: Optional[float] = None) -> tuple[Any, Any]:
        """Carry out ``member``'s reply and record its decision point. ``made_at`` (issue #129) is
        when what it signals or says is made, at once and in full; without it a signal is made
        during the next step and a message is heard once it has been said (``real_time``).
        Returns what it signalled and said (each None if nothing, and both None without ``made_at``)."""
        sim = self.sim
        self._close(member, "decision_point")
        agent = member.agent_id
        member.prompts += 1
        member.last_prompt_s = now
        member.clear_since_decision = False
        member.smallest_gap_m = math.inf
        plan = self._plan_of(member)
        if plan is not None:
            member.ended_noticed = max(member.ended_noticed, plan.decision_point)
        parsed: Optional[ParsedReply] = reply.parsed
        given: Optional[list[dict[str, Any]]] = None
        signal = said = None
        if parsed is not None:
            self.run.driver.give(sim, agent, parsed.steps, member.partner)
            given = [s.as_dict() for s in parsed.steps]
            member.driver_decisions.append(self._next_decision_index(agent))
            member.perceiver.decided(now, by_id[agent], parsed.intent, parsed.message, parsed.signal)
            member.replies.append(parsed)
            member.last_prompt, member.last_raw = prompt, reply.attempts[-1].raw_output
            if parsed.signal != "none":
                # Made during the step after the decision: after everyone looked at this
                # decision point, so that it is new to them (perceive counts what came after a look).
                when = now + sim.world.dt if made_at is None else made_at
                signal = self.exchange.signal(when, agent, parsed.signal, bodies, sim.world.obstacles)
            if parsed.message and self.condition == CONDITION_TALK:
                if made_at is None:
                    words = max(1, len(parsed.message.split()))
                    self._pending_speech.append((now + words / self.settings.speech_words_per_second, agent, parsed.message))
                else:
                    always = self.members if self.settings.always_heard else ()
                    said = self.exchange.say(made_at, agent, parsed.message, bodies, always=always)
        else:
            member.perceiver.looks.pop()  # it made no decision: its next view is from its last look
            if plan is None:
                self.run.driver.give(sim, agent, (), member.partner)  # it carries on as it is
                given = []
        self._record(member, reasons, view, prompt, reply, given, now, step)
        return (signal, said) if made_at is not None else (None, None)

    def _partner_distance(self, member: _Member, otherwise: Optional[float]) -> Optional[float]:
        """Centre to centre, to the partner the plan is carried out against (``distance_to_partner``);
        ``otherwise`` once the partner has arrived."""
        agents = self.sim.world.agents
        if member.partner is None or agents[member.partner].done:
            return otherwise
        return math.dist(agents[member.agent_id].pose.xy, agents[member.partner].pose.xy)

    def _factor_lines(self, agent: int) -> dict[str, Any]:
        """The lines of the session's factors in ``agent``'s view (RF-5): its own, its notes, what
        it is told of everyone it sees, and the setting; and how it sees each of them (RF-6), which
        is in its view only. Nothing without factors."""
        lines: dict[str, Any] = {}
        if self.factors is not None:
            lines.update({
                "own_lines": self.factors.own(agent), "notes": self.factors.notes(agent),
                "factor_lines": self.factors.seen_lines(), "situation_lines": self.factors.place(),
            })
        if self.pairwise is not None:
            lines["pairwise_lines"] = self.pairwise.lines_for(agent)
        return lines

    def _next_decision_index(self, agent: int) -> int:
        """The index, among ``agent``'s driver decisions, of the plan just given (taken up next step)."""
        return len(self.run.driver.outcomes(agent)) + sum(
            1 for entries in self.run.driver._pending.values() for entry in entries if entry[0] == agent
        ) - 1

    def _keep_unapplied(self, asked: Sequence[tuple], now: float, step: int) -> None:
        """The session is stopping: record every reply of this decision point received so far,
        none of them carried out, so that nothing paid for is lost (D13)."""
        for member, _, reasons, view, prompt, reply in asked:
            self._record(member, reasons, view, prompt, reply, None, now, step, number=member.prompts + 1)

    def _record(self, member, reasons, view, prompt, reply, given, now, step, number: Optional[int] = None) -> None:
        parsed = reply.parsed
        record = {
            "index": len(self.decision_points) + 1,
            "agent_id": member.agent_id,
            "partner_id": member.partner,
            "number": member.prompts if number is None else number,
            "step": step,
            "time_s": round(now, 6),
            "trigger_reasons": list(reasons),
            "view": view.as_dict(),
            "prompt": prompt.as_dict(),
            "attempts": [attempt.as_dict() for attempt in reply.attempts],
            "parse_error": reply.failure,
            "parsed": None if parsed is None else parsed.as_dict(),
            "plan_given": given,
            "coded": None if parsed is None else code_plan(parsed.steps, view.me.speed_mps),
            "until_next": None,
        }
        waited = self._waited.get(member.agent_id)
        if waited is not None and waited[0] == step:  # issue #178: named only when it was put off
            record["deferred_s"] = waited[1]
        self.decision_points.append(record)
        member.open_record = record

    def _close(self, member: _Member, ended_by: str) -> None:
        """What came of ``member``'s latest decision point, now that its next one (or the end) is here."""
        record = member.open_record
        if record is None:
            return
        plan = self._plan_of(member)
        record["until_next"] = {
            "time_s": round(self.sim.world.time, 6),
            "ended_by": ended_by,
            "plan_state": None if plan is None else plan.state,
            "plan_outcome": None if plan is None else plan.outcome,
            "smallest_gap_m": None if math.isinf(member.smallest_gap_m) else round(member.smallest_gap_m, 6),
        }
        member.open_record = None

    # --- between decision points ------------------------------------------------------------

    def _deliver_speech(self) -> None:
        now = self.sim.world.time
        due = [item for item in self._pending_speech if item[0] <= now + _EPS]
        if not due:
            return
        self._pending_speech = [item for item in self._pending_speech if item[0] > now + _EPS]
        bodies, _ = self._bodies()
        for _, speaker, message in due:
            if not self.sim.world.agents[speaker].done:
                self.exchange.say(now, speaker, message, bodies)

    def _after_step(self) -> None:
        sim = self.sim
        agents = sim.world.agents
        for member in self.members.values():
            if member.prompts and not member.clear_since_decision and not self._failing(member):
                member.clear_since_decision = True
        for k, p in enumerate(self.order):
            for q in self.order[k + 1:]:
                if agents[p].done or agents[q].done:
                    continue
                gap = math.dist(agents[p].pose.xy, agents[q].pose.xy) - agents[p].spec.radius - agents[q].spec.radius
                for agent in (p, q):
                    member = self.members[agent]
                    member.smallest_gap_m = min(member.smallest_gap_m, gap)
        if self._conflict_now():
            self._last_conflict_s = sim.world.time
        if self.settings.standoff_reask_s is not None:  # issue #190
            eps = sim.spec.deadlock.speed_eps
            moving = [agent for agent in self.order if not agents[agent].done]
            if moving and all(math.hypot(*agents[agent].velocity) <= eps for agent in moving):
                if self._still_since is None:
                    self._still_since = sim.world.time - sim.world.dt
            else:
                self._still_since = None

    # --- the end ----------------------------------------------------------------------------

    def _run_end_reason(self) -> Optional[str]:
        sim = self.sim
        if sim.status == STATUS_DEADLOCK or sim.deadlock:
            return END_DEADLOCK
        if sim.status == STATUS_COLLISION:
            return END_COLLISION
        if sim.status == STATUS_COMPLETED:
            return END_PASSED
        if sim.status is not None or sim.world.step_index >= sim.spec.max_steps:
            return END_TIME_LIMIT
        return None

    def _end_reason(self) -> Optional[str]:
        reason = self._run_end_reason()
        if reason is not None:
            return reason
        agents, margin = self.sim.world.agents, self.sim.spec.single_file_safety_margin
        # Two people standing still can read as separating by a rounding error, so a pair has
        # passed only if no conflict between them is predicted any more.
        if all(
            agents[p].done or agents[q].done or (self.sim._passed(p, q, margin) and not self.scenario.conflict_predicted(self.sim, p, q))
            for p, q in self.pairs
        ):
            return END_PASSED
        if self.sim.world.time - self._last_conflict_s >= self.settings.no_conflict_end_s - _EPS:
            if self.settings.no_conflict_waits_for_plans and self._plans_running():
                return None
            return END_NO_CONFLICT
        return None

    def _plans_running(self) -> bool:
        """A member's plan is still waiting for a start or running a step (issue #65)."""
        return any(plan.state in (WAITING, RUNNING) for plan in self.run.driver.plans.values())

    def _end_record(self, reason: str) -> dict[str, Any]:
        sim = self.sim
        still = self.run is not None and reason != END_PASSED and self._conflict_now()
        return {
            "reason": reason,
            "step": sim.world.step_index,
            "time_s": round(sim.world.time, 6),
            "conflict_still_predicted": still,
            "not_resolved_by_llm": reason in NOT_RESOLVED_ENDS or (reason == END_TIME_LIMIT and still),
        }

    # --- the debrief (D8) -------------------------------------------------------------------

    def _debrief(self) -> None:
        for agent in self.order:
            member = self.members[agent]
            if not member.replies:
                continue
            messages, templates = debrief_messages(member.last_prompt, member.last_raw or "", member.replies, self.debrief_template)
            metadata = {**self.labels, "kind": "debrief", "agent_id": agent, "agent_slot": member.slot, "decision_point": None}
            try:
                reply = request_with_retry(
                    self.client, messages, self.llm.model, self.llm.temperature, self.llm.max_tokens, self.llm.thinking,
                    metadata, partial(parse_debrief, side=self.debrief_template.side_question), self.debrief_template.retry(),
                )
            except Exception as exc:
                raise _Stopped(exc) from exc
            self.debriefs.append({
                "agent_id": agent,
                "templates": templates,
                "attempts": [attempt.as_dict() for attempt in reply.attempts],
                "parse_error": reply.failure,
                "parsed": None if reply.parsed is None else reply.parsed.as_dict(),
            })
            if reply.stopped is not None:
                raise _Stopped(reply.stopped)

    # --- what is recorded -------------------------------------------------------------------

    def attempts(self) -> list[dict[str, Any]]:
        return [a for dp in self.decision_points for a in dp["attempts"]] + [a for d in self.debriefs for a in d["attempts"]]

    def totals(self) -> dict[str, Any]:
        tokens = Usage().as_dict()
        for attempt in self.attempts():
            for key in tokens:
                tokens[key] += attempt["usage"].get(key, 0)
        return {
            "decision_points": len(self.decision_points),
            "debriefs": len(self.debriefs),
            "llm_calls": len(self.attempts()),
            "retries": sum(len(dp["attempts"]) - 1 for dp in self.decision_points) + sum(len(d["attempts"]) - 1 for d in self.debriefs),
            "tokens": tokens,
            "cost_usd": round(sum(a["cost_usd"] for a in self.attempts()), 10),
        }

    def as_dict(self) -> dict[str, Any]:
        driver = None if self.run is None else self.run.driver
        return {
            "outcome": self.outcome,
            "error": self.error,
            "condition": self.condition,
            "protocol": self.settings.as_dict(),
            "llm_view": self.view_settings.as_dict(),
            "max_decision_points_per_agent": self.max_dp,
            "max_attempts_per_call": MAX_ATTEMPTS_PER_TURN,
            "encounter": {
                "agents": list(self.order),
                "pairs": [list(pair) for pair in self.pairs],
                "left_out_by_cap": list(self.left_out),
                "trigger": self.trigger,
                "start_step": None if self.trigger is None else self.trigger["step"],
                "end": self.end,
                "orca_took_over": self.release,
                "prompted": [agent for agent in self.order if self.members[agent].prompts > 0],
                # issue #129: named only in a paused exchange
                **({"first_asked": self.first_asked} if self.settings.turn_taking else {}),
                # issue #178: named only with re-asks one at a time
                **({"reask_first": self.reask_first} if self.settings.reask_one_at_a_time else {}),
                # issue #119: named only when someone was due after the driver's release
                **({"not_prompted_after_release": sorted(self._not_prompted_after_release)} if self._not_prompted_after_release else {}),
            },
            "decision_points": self.decision_points,
            "debriefs": self.debriefs,
            "utterances": [
                {"time_s": round(u.time_s, 6), "speaker_id": u.speaker_id, "message": u.message,
                 "heard_by": {str(k): list(v) for k, v in sorted(u.heard_by.items())}}
                for u in self.exchange.utterances
            ],
            "signals": [
                {"time_s": round(s.time_s, 6), "signaller_id": s.signaller_id, "signal": s.signal, "seen_by": sorted(s.seen_by),
                 # issue #201: a sound's listeners and a touch's, only for those signals, so earlier records read as before
                 **({"heard_by": {str(k): list(v) for k, v in sorted(s.heard_by.items())}} if s.signal in SOUND_SIGNALS else {}),
                 **({"felt_by": {str(k): list(v) for k, v in sorted(s.felt_by.items())}} if s.signal in TOUCH_SIGNALS else {})}
                for s in self.exchange.signals
            ],
            "decisions": [] if driver is None else driver.decisions_record(),
            "release": self.release,
            "totals": self.totals(),
        }


class _Stopped(Exception):
    """The session must stop: the budget guard refused, or the model could not be used."""

    def __init__(self, cause: Exception):
        super().__init__(str(cause))
        self.cause = cause
