"""The sessions of a resolution experiment (issue #58, RF-3): which two people meet in which case,
under which condition.

The factors are issue #30's (``negsim.rulegen.design``), less speaking order: in this layer the
agents at one decision point are all prompted on the same world state, so nobody speaks first.

``age_pair``              ``same``, ``p1_older`` or ``p2_older``
``gender_pair``           ``same_female``, ``same_male``, ``p1_female`` or ``p1_male``
``task``                  ``none``, ``p1_urgent`` or ``p2_urgent``: each person's errand
``demographics_visible``  ``true`` or ``false``: whether age and gender are in what anyone is told
``mapping``               ``p1_lower`` or ``p1_higher``: which of the case's two agents is person 1

Person 1 and person 2 are slots of the design: the case's two people (``case["agents"]``). In a
crowd case anyone else the scenario brings into the encounter has no persona. The session list
is every condition, case and cell, each cell ``repeats`` times, shuffled by the design's seed. A
cell run more than once is in the **exact-repeat set** (D14): identical prompts, which measure
the model's own randomness.

**Which cells** (issue #62, RF-7; ``screening.py``; ``docs/screening-designs.md``) is the
design's ``kind``:

``full``        every combination of the levels (the default, and the only kind before RF-7)
``fractional``  a regular 2^(k-p) fractional factorial of resolution IV or higher, of ``cells``
                16 or 32 (by default the fewer that hold the factors): two-level factors only,
                each a column of the fraction, ``mapping`` included, so that it stays
                counterbalanced; a factor at one level is the same in every cell
``sample``      ``cells`` cells drawn from the full factorial with the seed, each factor's levels
                as equally often as the number allows

Three more keys, each optional: ``geometries`` (D14), the cases the design runs on, of one
encounter type, every cell once on each and the geometry recorded on the session; ``exact_repeats``
(D14), ``{cells, times}``, that many cells, chosen with the seed and balanced, each run ``times``
times in all on one geometry; and ``counterfactual_pairs``, each a base cell and a factor, run as
two sessions identical but for that factor and linked by a ``pair_id``. A config with none of
the four keys (and no ``kind``) has the same cells, session ids and records as before.

**The core and situational factors** (issue #60, RF-5; ``negsim.resolution.factors``) are
optional: a config that names none of them has the same cells, session ids and records as
before. Each core factor has two levels, ``neither`` (both people at the base level) and ``p1``
(person 1 at the other level, person 2 at the base); ``mapping`` balances which of the case's
agents is person 1.

``urgency``               ``neither`` or ``p1``: both errands routine, or person 1's urgent.
                          The two-level form of ``task``: a design has one or the other
``mobility_aid``, ``load``, ``distraction``, ``assertiveness``, ``residence``, ``memory_note``
                          ``neither`` or ``p1``
``<name>_visible``        ``true`` or ``false``, for ``mobility_aid``, ``load`` and
                          ``distraction``: whether others are told it (a switch of a factor
                          the design varies; ``true`` when left out)
``surroundings``          ``quiet`` or ``busy``: the setting, the same for both
``time_of_day``           ``daytime`` or ``late_night``: the same

**The pairwise perception factors** (issue #61, RF-6; ``negsim.resolution.pairwise``) are optional
too: a config that names none of them has the same cells, ids and records as before. Each is a
level of how one person sees the other; 0 is person 1 and 1 is person 2.

``attractiveness_0_sees_1``  ``unremarkable`` or ``attractive``: how person 1 sees person 2
``attractiveness_1_sees_0``  the same, person 2 looking at person 1
``familiarity``              ``strangers`` or ``acquaintances``: the same for both
``attractiveness_visible``, ``familiarity_visible``
                             ``true`` or ``false``: whether the observer is told it at all (a
                             switch of a factor the design varies; ``true`` when left out)

A session's ``pairwise`` block holds them in issue #61's format. Perceived attractiveness is off
unless a design names it, and a paid run with it waits for the ethics sign-off
(``negsim.ethics``; ``experiment.py``).

**Real ethnicity** (issue #92, RF-26; ``negsim.resolution.ethnicity``; ``docs/ethnicity.md``)
replaces the fictional group of issue #32 in this track; the fictional group stays only in the
rule-generation layer. Optional too: a config that names neither factor is as before.

``ethnicity_pair``     ``same`` or ``different``: whether the two people are of one group. Each
                       session's two groups are drawn with the design's seed at the shares of
                       ``ethnicity_shares`` (default ``configs/resolution/ethnicity_sg_2026.yaml``),
                       person 1 first, and kept on the personas (``ethnicity``)
``ethnicity_visible``  ``true`` or ``false``: whether each is told the other's (a switch of
                       ``ethnicity_pair``; ``true`` when left out); one's own is always told

``ethnicity_draw`` (a key of the design, not a factor): ``real`` (the default), person 1 at the
shares; or ``balanced``, every group equally often in a fixed rotation, each session weighted back
to the shares (``ethnicity_weight``; ``ethnicity.py``).

A paid run that varies it waits for the ethics sign-off (``negsim.ethics``; ``experiment.py``).

**Everyone else in the case** (issue #110, RF-32; a key of the design, optional). By default only
the design's two people have a persona, and anyone else the scenario brings into the encounter has
none. ``others: {age, gender}`` gives each other person of the case one: ``age`` (default
``base_age``), ``gender`` (``female``, ``male``, or ``as_companion``: the gender of the design's
person walking in their group, for a case whose scenario has groups), a routine errand, and the
base level of every core factor the design varies, so that their own lines and what others see of
them render as the design's two people's do. Not with real ethnicity or a pairwise factor, which
are drawn or set for the two only. A config without it is as before.

Issue #117 (RF-35): ``others: {population: configs/populations/<name>.yaml}`` draws everyone else
from a population profile instead (``negsim.populations``, exact shares, ``quota_people``): their age,
gender and every core factor the design varies, at the profile's level or at its base level, with a
routine errand. The draw is seeded by the design's seed, the case and the cell, so every session of
one case and cell (an exact repeat) has the same people, and a different case or cell different ones.
Not with ``load``: a suitcase widens a body, which would change the case's run.
"""

from __future__ import annotations

import hashlib
import itertools
import json
import math
import random
from dataclasses import dataclass, field, replace
from typing import Any, Mapping, Optional, Sequence

from ..configutil import ConfigError, as_number, check_keys, resolve_path
from ..personas.schema import ATTRIBUTES, FACTOR_ATTRIBUTES
from ..populations import Profile, quota_people
from ..rulegen.design import DEFAULT_TASKS, FACTOR_LEVELS as RULEGEN_LEVELS, personas_of, visibility_of
from .ethnicity import (
    DIFFERENT, DRAW_BALANCED, DRAW_REAL, DRAWS, ETHNICITY_FACTORS, GROUPS, PAIR_FACTOR, PAIR_LEVELS, SAME, SHARES_CONFIG, SWITCH_FACTOR,
    EthnicityShares, balanced_assignment, weights,
)
from .factors import SITUATIONS, SWITCHES
from .pairwise import ATTRACTIVENESS_FACTORS, DESIGN_FACTORS as PAIRWISE_DESIGN, LEVELS as PAIRWISE_LEVELS, SWITCHES as PAIRWISE_SWITCHES, block_for
from .screening import DesignError, aliasing_problems, balanced_sample, balanced_subset, fraction, smallest_runs
from .view import ALL_CONDITIONS

#: The factors of issue #58: a design names all of them, but ``task`` may give way to ``urgency``.
FACTORS = ("age_pair", "gender_pair", "task", "demographics_visible", "mapping")
#: The core factors of issue #60, coded by who has the other level.
NEITHER, P1 = "neither", "p1"
PERSON_FACTORS = FACTOR_ATTRIBUTES
SWITCH_FACTORS = tuple(SWITCHES.values())
SITUATION_FACTORS = tuple(SITUATIONS)
#: The factors of issue #60 (RF-5).
RF5_FACTORS = (*PERSON_FACTORS, *SWITCH_FACTORS, *SITUATION_FACTORS)
#: The pairwise perception factors of issue #61 (RF-6), and their switches.
PAIRWISE_FACTORS = tuple(PAIRWISE_DESIGN)
PAIRWISE_SWITCH_FACTORS = tuple(PAIRWISE_SWITCHES.values())
#: Every factor, in the order a cell, its id and an outcome row list them; the factors of
#: issue #58 keep their order among themselves.
ALL_FACTORS = (
    "age_pair", "gender_pair", "task", *PERSON_FACTORS, PAIR_FACTOR, "demographics_visible", *SWITCH_FACTORS, SWITCH_FACTOR,
    *SITUATION_FACTORS, *PAIRWISE_FACTORS, *PAIRWISE_SWITCH_FACTORS, "mapping", "headphones",
)
#: Issue #77 (RF-21): who wears headphones, and so hears only within ``llm_view.headphones_hearing_m``:
#: no one, or the one of the two who starts ahead (the one overtaken). Not told to either of them, and
#: not seen. Last in :data:`ALL_FACTORS`, so that an earlier design's cells and ids are unchanged.
HEADPHONES, HEADPHONES_AHEAD = "headphones", "ahead"
FACTOR_LEVELS: dict[str, tuple[Any, ...]] = {
    **{name: RULEGEN_LEVELS[name] for name in FACTORS},
    **{name: (NEITHER, P1) for name in PERSON_FACTORS},
    **{name: (True, False) for name in SWITCH_FACTORS},
    **SITUATIONS,
    **{name: PAIRWISE_LEVELS[factor] for name, (factor, _, _) in PAIRWISE_DESIGN.items()},
    **{name: (True, False) for name in PAIRWISE_SWITCH_FACTORS},
    PAIR_FACTOR: PAIR_LEVELS,  # issue #92
    SWITCH_FACTOR: (True, False),
    "headphones": (NEITHER, "ahead"),  # issue #77
}
REQUIRED = ("age_pair", "gender_pair", "demographics_visible", "mapping")
CONDITION_LETTER = {"independent": "I", "non_verbal": "N", "talk": "T", "silent": "S"}  # silent: issue #129
#: The kinds of design (issue #62): which cells of the full factorial a design runs.
KIND_FULL, KIND_FRACTIONAL, KIND_SAMPLE = "full", "fractional", "sample"
KINDS = (KIND_FULL, KIND_FRACTIONAL, KIND_SAMPLE)
#: A counterfactual pair's two sessions.
ROLE_BASE, ROLE_FLIPPED = "base", "flipped"
#: Issue #110: how a person outside the design's two gets their gender.
AS_COMPANION = "as_companion"
OTHER_GENDERS = ("female", "male", AS_COMPANION)
#: Issue #92: what a counterfactual pair may flip besides a design factor: one person's group of
#: real ethnicity, with both groups fixed by the pair (``ethnicity: {p1, p2}``) instead of drawn.
GROUP_FLIPS = ("p1_ethnicity", "p2_ethnicity")


def pair_level(groups: tuple[str, str]) -> str:
    """``same`` or ``different``: the level of ``ethnicity_pair`` two groups make."""
    return SAME if groups[0] == groups[1] else DIFFERENT


@dataclass(frozen=True)
class CounterfactualPair:
    """Two cells identical but for ``factor``: ``base``, and ``base`` with ``factor`` at ``to``.

    Issue #92: ``factor`` may also be ``p1_ethnicity`` or ``p2_ethnicity``, with ``groups`` the
    base's two groups (person 1, person 2), fixed rather than drawn: the flipped session has that
    person's group at ``to`` and everything else the same. Its ``ethnicity_pair`` follows from
    the groups (a Malay and a Chinese person flipped to two Malay people is ``same``)."""

    base: Mapping[str, Any]
    factor: str
    to: Any
    groups: Optional[tuple[str, str]] = None

    @property
    def flipped_groups(self) -> Optional[tuple[str, str]]:
        if self.groups is None:
            return None
        return (self.to, self.groups[1]) if self.factor == "p1_ethnicity" else (self.groups[0], self.to)

    @property
    def flipped(self) -> dict[str, Any]:
        if self.groups is not None:
            return {**self.base, PAIR_FACTOR: pair_level(self.flipped_groups)}
        return {**self.base, self.factor: self.to}

    def groups_for(self, role: str) -> Optional[tuple[str, str]]:
        """The fixed groups of the pair's ``base`` or ``flipped`` session; ``None`` if drawn."""
        return self.groups if role == ROLE_BASE else self.flipped_groups

    @property
    def change(self) -> Optional[str]:
        """What a group flip changes, ``chinese->indian``; ``None`` for a design factor."""
        if self.groups is None:
            return None
        return f"{self.groups[0 if self.factor == 'p1_ethnicity' else 1]}->{self.to}"

    @property
    def code(self) -> str:
        """Eight hexadecimal characters that name the pair: its base cell, factor and level (and,
        for a group flip, the base's groups)."""
        named = {"base": cell_code(self.base), "factor": self.factor, "to": self.to}
        if self.groups is not None:  # issue #92: only then, so that every other pair keeps its code
            named["groups"] = list(self.groups)
        return hashlib.sha256(json.dumps(named, sort_keys=True).encode("utf-8")).hexdigest()[:8]

    def as_dict(self) -> dict[str, Any]:
        described = {"base": dict(self.base), "factor": self.factor, "to": self.to}
        if self.groups is not None:
            described["ethnicity"] = {"p1": self.groups[0], "p2": self.groups[1]}
        return described


@dataclass(frozen=True)
class OthersSpec:
    """Issue #110: the persona of everyone in a case beyond the design's two people. Issue #117:
    or ``population``, a profile they are drawn from (``age`` and ``gender`` then ``None``)."""

    age: Optional[int]
    gender: Optional[str]
    population: Optional[str] = None

    def as_dict(self) -> dict[str, Any]:
        if self.population is not None:  # issue #117
            return {"population": self.population}
        return {"age": self.age, "gender": self.gender}


@dataclass(frozen=True)
class ResolutionDesign:
    seed: int
    levels: Mapping[str, tuple[Any, ...]]
    repeats: int = 1
    base_age: int = 25
    age_difference: int = 45
    tasks: Mapping[str, str] = field(default_factory=lambda: dict(DEFAULT_TASKS))
    #: Issue #62: which cells (``full``, ``fractional``, ``sample``), and how many (``None`` for a
    #: full design; for a fractional one, the run size, 16 or 32).
    kind: str = KIND_FULL
    size: Optional[int] = None
    #: Issue #62 (D14): the cases the design runs on, ``id`` or ``id@version``; empty when the
    #: config's ``cases`` choose them.
    geometries: tuple[str, ...] = ()
    #: Issue #62 (D14): ``(cells, times)`` of the exact-repeat set, or ``None``.
    exact_repeats: Optional[tuple[int, int]] = None
    counterfactual_pairs: tuple[CounterfactualPair, ...] = ()
    #: Whether the config named ``kind``: an older config is described as before.
    kind_given: bool = False
    #: Issue #92: the shares the groups are drawn at, for a design that varies ``ethnicity_pair``.
    ethnicity_shares: Optional[EthnicityShares] = None
    #: Issue #92: how the groups are drawn, ``real`` or ``balanced``.
    ethnicity_draw: str = DRAW_REAL
    #: Issue #110: the persona of everyone beyond the design's two, or ``None`` (they have none).
    others: Optional[OthersSpec] = None

    #: ``personas_of`` reads it: the fictional group is never on in this layer.
    groups = None

    @property
    def factors(self) -> tuple[str, ...]:
        """The factors this design varies, in :data:`ALL_FACTORS` order."""
        return tuple(name for name in ALL_FACTORS if name in self.levels)

    @property
    def uses_factors(self) -> bool:
        """Whether it varies a core or situational factor of issue #60, or real ethnicity (issue
        #92), whose lines are in the factor template too."""
        return any(name in RF5_FACTORS or name in ETHNICITY_FACTORS for name in self.levels)

    @property
    def uses_ethnicity(self) -> bool:
        """Whether it varies real ethnicity (issue #92): then a paid run needs the ethics sign-off."""
        return PAIR_FACTOR in self.levels

    @property
    def uses_pairwise(self) -> bool:
        """Whether it varies a pairwise perception factor of issue #61."""
        return any(name in PAIRWISE_FACTORS for name in self.levels)

    @property
    def uses_attractiveness(self) -> bool:
        """Whether it varies perceived attractiveness: then a paid run needs the ethics sign-off."""
        return any(name in ATTRACTIVENESS_FACTORS for name in self.levels)

    @classmethod
    def from_config(cls, raw: Any, where: str = "design") -> "ResolutionDesign":
        check_keys(
            raw, where, ("seed", "factors"),
            ("repeats", "base_age", "age_difference", "tasks", "kind", "cells", "geometries", "exact_repeats", "counterfactual_pairs",
             "ethnicity_shares", "ethnicity_draw", "others"),
        )
        factors = check_keys(raw["factors"], f"{where}.factors", REQUIRED, tuple(name for name in ALL_FACTORS if name not in REQUIRED))
        if ("task" in factors) == ("urgency" in factors):
            raise ConfigError(f"{where}.factors: name task or urgency (its two-level form), not both and not neither")
        for attribute, switch in SWITCHES.items():
            if switch in factors and attribute not in factors:
                raise ConfigError(f"{where}.factors.{switch}: switches {attribute}, which the design does not vary")
        for factor, switch in PAIRWISE_SWITCHES.items():
            setting = [name for name, (of, _, _) in PAIRWISE_DESIGN.items() if of == factor]
            if switch in factors and not any(name in factors for name in setting):
                raise ConfigError(f"{where}.factors.{switch}: switches {factor}, which the design does not vary (name {' or '.join(setting)})")
        if SWITCH_FACTOR in factors and PAIR_FACTOR not in factors:
            raise ConfigError(f"{where}.factors.{SWITCH_FACTOR}: switches real ethnicity, which the design does not vary (name {PAIR_FACTOR})")
        for key in ("ethnicity_shares", "ethnicity_draw"):
            if raw.get(key) is not None and PAIR_FACTOR not in factors:
                raise ConfigError(f"{where}.{key}: for a design that varies {PAIR_FACTOR}")
        if raw.get("ethnicity_draw", DRAW_REAL) not in DRAWS:
            raise ConfigError(f"{where}.ethnicity_draw: one of {list(DRAWS)}, got {raw.get('ethnicity_draw')!r}")
        levels = {}
        for name in (name for name in ALL_FACTORS if name in factors):
            chosen = factors[name]
            allowed = FACTOR_LEVELS[name]
            if not isinstance(chosen, list) or not chosen:
                raise ConfigError(f"{where}.factors.{name}: a non-empty list of levels from {list(allowed)}")
            unknown = [level for level in chosen if level not in allowed or isinstance(level, bool) != isinstance(allowed[0], bool)]
            if unknown:
                raise ConfigError(f"{where}.factors.{name}: unknown level(s) {unknown}; the levels are {list(allowed)}")
            if len(set(chosen)) != len(chosen):
                raise ConfigError(f"{where}.factors.{name}: a level is listed twice")
            levels[name] = tuple(chosen)
        base_age = int(as_number(raw.get("base_age", 25), f"{where}.base_age", minimum=1))
        difference = int(as_number(raw.get("age_difference", 45), f"{where}.age_difference", minimum=1))
        if base_age + difference > 120:
            raise ConfigError(f"{where}: base_age + age_difference must be a possible age, at most 120")
        tasks = dict(DEFAULT_TASKS)
        if raw.get("tasks") is not None:
            check_keys(raw["tasks"], f"{where}.tasks", ("urgent", "routine"))
            tasks = {key: " ".join(str(raw["tasks"][key]).split()) for key in ("urgent", "routine")}
        kind = str(raw.get("kind", KIND_FULL))
        if kind not in KINDS:
            raise ConfigError(f"{where}.kind: one of {list(KINDS)}, got {kind!r}")
        others = None
        if raw.get("others") is not None and isinstance(raw["others"], Mapping) and "population" in raw["others"]:  # issue #117
            block = check_keys(raw["others"], f"{where}.others", ("population",), ())
            drawn_for_two = [name for name in factors if name in ETHNICITY_FACTORS or name in PAIRWISE_FACTORS or name in PAIRWISE_SWITCH_FACTORS]
            if drawn_for_two:
                raise ConfigError(f"{where}.others: not with {drawn_for_two}, which are drawn or set for the design's two people only")
            if "load" in factors:  # a suitcase widens a body (issue #60); only the design's two have a radius set
                raise ConfigError(f"{where}.others.population: not with load, which would widen bystanders' bodies and change the case's run")
            population = str(block["population"])
            Profile.load(resolve_path(population))  # refused here if it does not load
            others = OthersSpec(None, None, population)
        elif raw.get("others") is not None:  # issue #110
            block = check_keys(raw["others"], f"{where}.others", ("gender",), ("age",))
            if block["gender"] not in OTHER_GENDERS:
                raise ConfigError(f"{where}.others.gender: one of {list(OTHER_GENDERS)}, got {block['gender']!r}")
            age = int(as_number(block.get("age", base_age), f"{where}.others.age", minimum=1))
            if age > 120:
                raise ConfigError(f"{where}.others.age: a possible age, at most 120")
            drawn_for_two = [name for name in factors if name in ETHNICITY_FACTORS or name in PAIRWISE_FACTORS or name in PAIRWISE_SWITCH_FACTORS]
            if drawn_for_two:
                raise ConfigError(f"{where}.others: not with {drawn_for_two}, which are drawn or set for the design's two people only")
            others = OthersSpec(age, block["gender"])
        size = None
        if kind == KIND_FULL and raw.get("cells") is not None:
            raise ConfigError(f"{where}.cells: a full design has every cell; cells is for kind fractional or sample")
        if kind == KIND_SAMPLE and raw.get("cells") is None:
            raise ConfigError(f"{where}.cells: a sample needs the number of cells to draw")
        if raw.get("cells") is not None:
            size = int(as_number(raw["cells"], f"{where}.cells", minimum=1))
        design = cls(
            seed=int(as_number(raw["seed"], f"{where}.seed", minimum=0)),
            levels=levels,
            repeats=int(as_number(raw.get("repeats", 1), f"{where}.repeats", minimum=1)),
            base_age=base_age,
            age_difference=difference,
            tasks=tasks,
            kind=kind,
            size=size,
            geometries=cls._geometries(raw.get("geometries"), f"{where}.geometries"),
            kind_given="kind" in raw,
            ethnicity_shares=EthnicityShares.load(resolve_path(raw.get("ethnicity_shares") or SHARES_CONFIG)) if PAIR_FACTOR in factors else None,
            ethnicity_draw=str(raw.get("ethnicity_draw", DRAW_REAL)),
            others=others,
        )
        if kind == KIND_FRACTIONAL:
            try:
                design = replace(design, size=size or smallest_runs(len(design.screened)))
            except DesignError as exc:
                raise ConfigError(f"{where}: {exc}") from exc
        try:
            cells = design.cell_list()
        except DesignError as exc:
            raise ConfigError(f"{where}: {exc}") from exc
        if raw.get("exact_repeats") is not None:
            block = check_keys(raw["exact_repeats"], f"{where}.exact_repeats", ("cells", "times"))
            chosen = int(as_number(block["cells"], f"{where}.exact_repeats.cells", minimum=1))
            times = int(as_number(block["times"], f"{where}.exact_repeats.times", minimum=2))
            if chosen > len(cells):
                raise ConfigError(f"{where}.exact_repeats.cells: {chosen}, but the design has {len(cells)} cell(s)")
            if design.repeats > 1:
                raise ConfigError(f"{where}: repeats runs every cell again; exact_repeats picks a few. Name one, not both")
            design = replace(design, exact_repeats=(chosen, times))
        pairs = raw.get("counterfactual_pairs")
        if pairs is not None:
            if not isinstance(pairs, list) or not pairs:
                raise ConfigError(f"{where}.counterfactual_pairs: a non-empty list of {{base, factor, to}}")
            found = tuple(design._pair(entry, f"{where}.counterfactual_pairs[{k}]") for k, entry in enumerate(pairs))
            codes = [pair.code for pair in found]
            if len(set(codes)) != len(codes):
                raise ConfigError(f"{where}.counterfactual_pairs: a pair is listed twice")
            design = replace(design, counterfactual_pairs=found)
        return design

    @staticmethod
    def _geometries(raw: Any, where: str) -> tuple[str, ...]:
        if raw is None:
            return ()
        if not isinstance(raw, list) or not raw or not all(isinstance(entry, str) and entry for entry in raw):
            raise ConfigError(f"{where}: a non-empty list of case ids, each id or id@version")
        ids = [entry.partition("@")[0] for entry in raw]
        if len(set(ids)) != len(ids):
            raise ConfigError(f"{where}: a case is listed twice")
        return tuple(raw)

    def _pair(self, raw: Any, where: str) -> CounterfactualPair:
        """A counterfactual pair from the config: ``base`` gives a level of every factor the design
        varies (one with a single level may be left out), ``factor`` the one that differs, and
        ``to`` its other level (left out when the factor has only two levels). Issue #92:
        ``factor`` ``p1_ethnicity`` or ``p2_ethnicity`` flips one person's group, with ``ethnicity:
        {p1, p2}`` the base's two groups and ``to`` the flipped person's other group."""
        entry = check_keys(raw, where, ("base", "factor"), ("to", "ethnicity"))
        base = check_keys(entry["base"], f"{where}.base", self.screened, tuple(name for name in self.factors if name not in self.screened))
        cell = {}
        for name in self.factors:
            level = base.get(name, self.levels[name][0])
            if level not in self.levels[name] or isinstance(level, bool) != isinstance(self.levels[name][0], bool):
                raise ConfigError(f"{where}.base.{name}: one of the design's levels, {list(self.levels[name])}, got {level!r}")
            cell[name] = level
        factor = entry["factor"]
        if factor in GROUP_FLIPS:
            return self._group_flip(entry, cell, where)
        if entry.get("ethnicity") is not None:
            raise ConfigError(f"{where}.ethnicity: the groups are fixed only by a pair that flips {' or '.join(GROUP_FLIPS)}")
        if factor not in self.factors:
            raise ConfigError(f"{where}.factor: a factor the design names, one of {list(self.factors)}, got {factor!r}")
        if factor == "mapping":
            raise ConfigError(f"{where}.factor: the two sessions of a pair keep the same mapping; flip another factor")
        allowed = FACTOR_LEVELS[factor]
        others = [level for level in allowed if level != cell[factor]]
        if "to" not in entry and len(others) != 1:
            raise ConfigError(f"{where}.to: {factor} has more than two levels; name the one to flip to, from {others}")
        to = entry.get("to", others[0] if others else None)
        if to not in others or isinstance(to, bool) != isinstance(allowed[0], bool):
            raise ConfigError(f"{where}.to: a level of {factor} other than the base's, one of {others}, got {to!r}")
        return CounterfactualPair(cell, factor, to)

    def _group_flip(self, entry: Mapping[str, Any], cell: Mapping[str, Any], where: str) -> CounterfactualPair:
        """Issue #92: a pair that flips one person's group of real ethnicity."""
        factor = entry["factor"]
        if not self.uses_ethnicity:
            raise ConfigError(f"{where}.factor: {factor} flips a person's group, and the design does not vary {PAIR_FACTOR}")
        given = check_keys(entry.get("ethnicity"), f"{where}.ethnicity", ("p1", "p2"))
        groups = (given["p1"], given["p2"])
        for who, group in zip(("p1", "p2"), groups):
            if group not in GROUPS:
                raise ConfigError(f"{where}.ethnicity.{who}: one of {list(GROUPS)}, got {group!r}")
        if cell[PAIR_FACTOR] != pair_level(groups):
            raise ConfigError(f"{where}.base.{PAIR_FACTOR}: {groups[0]} and {groups[1]} are {pair_level(groups)!r}, not {cell[PAIR_FACTOR]!r}")
        mine = groups[0] if factor == "p1_ethnicity" else groups[1]
        to = entry.get("to")
        if to not in GROUPS or to == mine:
            raise ConfigError(f"{where}.to: a group other than {mine!r}, one of {[g for g in GROUPS if g != mine]}, got {to!r}")
        pair = CounterfactualPair(cell, factor, to, groups)
        if pair.flipped[PAIR_FACTOR] not in self.levels[PAIR_FACTOR]:
            raise ConfigError(f"{where}.to: the flipped session would be {PAIR_FACTOR} {pair.flipped[PAIR_FACTOR]!r}, which the design does not run")
        return pair

    @property
    def screened(self) -> tuple[str, ...]:
        """The factors a screening design varies: those with more than one level."""
        return tuple(name for name in self.factors if len(self.levels[name]) > 1)

    def cell_list(self) -> list[dict[str, Any]]:
        """The design's cells, each a level of every factor, in :data:`ALL_FACTORS` order."""
        names = self.factors
        if self.kind == KIND_FULL:
            return [dict(zip(names, values)) for values in itertools.product(*(self.levels[name] for name in names))]
        fixed = {name: self.levels[name][0] for name in names if len(self.levels[name]) == 1}
        varied = self.screened
        if self.kind == KIND_FRACTIONAL:
            wider = [name for name in varied if len(self.levels[name]) != 2]
            if wider:
                raise DesignError(f"a fractional design takes two-level factors only: {wider} have more; narrow each to two levels, or use kind sample")
            rows = fraction(len(varied), self.size)
            problems = aliasing_problems(rows, varied)
            if problems:  # never, for a design of the tables; checked on the cells all the same
                raise DesignError(f"the fraction is not of resolution IV: {'; '.join(problems)}")
            chosen = [{name: self.levels[name][0 if sign < 0 else 1] for name, sign in zip(varied, row)} for row in rows]
        else:
            draws = balanced_sample([self.levels[name] for name in varied], self.size, random.Random(f"sample:{self.seed}"))
            chosen = [dict(zip(varied, values)) for values in draws]
        return [{name: {**fixed, **cell}[name] for name in names} for cell in chosen]

    def cells(self) -> int:
        if self.kind == KIND_FULL:
            return math.prod(len(self.levels[name]) for name in self.factors)
        return int(self.size)

    def exact_repeat_plan(self, cells: Sequence[Mapping[str, Any]], case_ids: Sequence[str]) -> dict[tuple[str, str], int]:
        """The exact-repeat set (D14): ``(cell code, case id)`` to how many times in all, for the
        cells chosen with the seed (balanced across each factor's levels where possible), each on
        one case, the cases taken in turn in an order drawn with the seed. Empty without one."""
        if self.exact_repeats is None:
            return {}
        count, times = self.exact_repeats
        rng = random.Random(f"exact_repeats:{self.seed}")
        chosen = balanced_subset(cells, {name: self.levels[name] for name in self.screened}, count, rng)
        rng.shuffle(chosen)
        return {(cell_code(cells[index]), case_ids[k % len(case_ids)]): times for k, index in enumerate(chosen)}

    def as_dict(self) -> dict[str, Any]:
        described = {
            "seed": self.seed,
            "factors": {name: list(levels) for name, levels in self.levels.items()},
            "repeats": self.repeats,
            "base_age": self.base_age,
            "age_difference": self.age_difference,
            "tasks": dict(self.tasks),
        }
        # Issue #62: only what a config names, so that an older config is described as before.
        if self.kind_given or self.kind != KIND_FULL:
            described["kind"] = self.kind
        if self.size is not None:
            described["cells"] = self.size
        if self.geometries:
            described["geometries"] = list(self.geometries)
        if self.exact_repeats is not None:
            described["exact_repeats"] = {"cells": self.exact_repeats[0], "times": self.exact_repeats[1]}
        if self.counterfactual_pairs:
            described["counterfactual_pairs"] = [pair.as_dict() for pair in self.counterfactual_pairs]
        if self.ethnicity_shares is not None:  # issue #92: only when used
            described["ethnicity_shares"] = self.ethnicity_shares.as_dict()
            if self.ethnicity_draw != DRAW_REAL:  # only when not the default
                described["ethnicity_draw"] = self.ethnicity_draw
        if self.others is not None:  # issue #110: only when used
            described["others"] = self.others.as_dict()
        return described

    def ethnicity_assignment(self, units: Mapping[tuple[str, str], set]) -> dict[tuple[str, str], dict[str, tuple[str, str]]]:
        """Issue #92: for each unit, ``(case id, cell code)`` or ``(case id, "x" + pair code)``, and
        each level of ``ethnicity_pair`` it runs at, person 1's group and person 2's. ``real``:
        drawn from the stream of the design's seed, the case and the cell or pair. ``balanced``:
        :func:`~negsim.resolution.ethnicity.balanced_assignment`."""
        if self.ethnicity_draw == DRAW_BALANCED:
            return balanced_assignment({unit: frozenset(levels) for unit, levels in units.items()}, self.seed)
        return {
            (case_id, draw): {level: self.ethnicity_shares.draw(level, f"{self.seed}:{case_id}:{draw}") for level in sorted(levels)}
            for (case_id, draw), levels in units.items()
        }


def cell_code(cell: Mapping[str, Any]) -> str:
    """Eight hexadecimal characters that name a cell of the design (of the factors it has, so a
    cell of the factors of issue #58 keeps its code)."""
    return hashlib.sha256(json.dumps({name: cell[name] for name in ALL_FACTORS if name in cell}, sort_keys=True).encode("utf-8")).hexdigest()[:8]


def personas_for(
    cell: Mapping[str, Any], agents: tuple[int, int], design: "ResolutionDesign", ethnicity: Optional[tuple[str, str]] = None,
) -> dict[int, dict[str, Any]]:
    """The two people of a cell, each assigned to an agent: the age, gender, errand and urgency
    of issue #30, then each core factor the cell varies (issue #60). ``urgency`` picks both errands.
    ``ethnicity`` (issue #92) is person 1's group and person 2's, when the design varies it."""
    people = personas_of({**cell, "task": cell.get("task", "none")}, agents, design)
    lower, higher = agents
    first, second = (lower, higher) if cell["mapping"] == "p1_lower" else (higher, lower)
    for name in PERSON_FACTORS:
        if name not in cell:
            continue
        base, other = ATTRIBUTES[name].levels
        for agent, level in ((first, other if cell[name] == P1 else base), (second, base)):
            if name == "urgency":
                people[agent]["task"] = design.tasks[level]
            people[agent][name] = level
    if ethnicity is not None:
        people[first]["ethnicity"], people[second]["ethnicity"] = ethnicity
    return people


def others_for(
    cell: Mapping[str, Any], people: Mapping[int, Mapping[str, Any]], others: Mapping[int, Optional[int]], design: "ResolutionDesign",
    key: str = "",
) -> dict[int, dict[str, Any]]:
    """Issue #110: the personas of everyone beyond the design's two (``others``: each such agent, and
    the design person walking in their group, or ``None``), as ``design.others`` says. Issue #117:
    with a ``population``, drawn from it, seeded by ``key``."""
    spec = design.others
    out = {}
    if spec.population is not None:  # issue #117
        profile = Profile.load(resolve_path(spec.population))
        agents = sorted(int(agent) for agent in others)
        drawn = quota_people(profile, len(agents), f"{design.seed}:{key}")
        for index, agent in enumerate(agents):
            person = drawn[index]
            persona: dict[str, Any] = {"age": person["age"], "gender": person["gender"], "task": design.tasks["routine"], "urgency": "routine"}
            for name in PERSON_FACTORS:
                if name in cell and name != "urgency":
                    persona[name] = person.get(name, ATTRIBUTES[name].levels[0])
            out[agent] = persona
        return out
    for agent, companion in sorted(others.items()):
        if spec.gender == AS_COMPANION:
            if companion is None:
                raise ConfigError(f"design.others.gender: as_companion, but agent {agent} walks with neither of the design's two people")
            gender = people[companion]["gender"]
        else:
            gender = spec.gender
        persona: dict[str, Any] = {"age": spec.age, "gender": gender, "task": design.tasks["routine"], "urgency": "routine"}
        for name in PERSON_FACTORS:
            if name in cell and name != "urgency":
                persona[name] = ATTRIBUTES[name].levels[0]
        out[int(agent)] = persona
    return out


def visibility_for(cell: Mapping[str, Any]) -> dict[str, bool]:
    """The visibility settings of issue #30, and the switch of each observable core factor the
    cell varies (on unless the cell switches it off)."""
    visibility = visibility_of(cell)
    for attribute, switch in SWITCHES.items():
        if attribute in cell:
            visibility[attribute] = bool(cell.get(switch, True))
    for factor, switch in PAIRWISE_SWITCHES.items():  # issue #61: whether the observer is told it
        if any(name in cell for name, (of, _, _) in PAIRWISE_DESIGN.items() if of == factor):
            visibility[factor] = bool(cell.get(switch, True))
    if PAIR_FACTOR in cell:  # issue #92: whether each is told the other's ethnicity
        visibility["ethnicity"] = bool(cell.get(SWITCH_FACTOR, True))
    return visibility


@dataclass(frozen=True)
class Session:
    session_id: str
    index: int
    condition: str
    case_id: str
    case_version: int
    scenario: str  # the plug-in
    agents: tuple[int, int]  # the case's two people
    cell: Mapping[str, Any]
    repeat: int
    exact_repeat_set: bool
    #: The two people's personas: ``age``, ``gender``, ``task`` (text or None), ``urgency``, and
    #: each core factor the design varies (issue #60); ``ethnicity`` when the design varies it
    #: (issue #92).
    personas: Mapping[int, Mapping[str, Any]]
    visibility: Mapping[str, bool]
    #: Issue #62, only when used: the case's geometry when the design lists ``geometries`` (D14),
    #: and a counterfactual pair's id, this session's role in it and the factor that differs.
    geometry: Optional[str] = None
    pair_id: Optional[str] = None
    pair_role: Optional[str] = None
    pair_factor: Optional[str] = None
    #: Issue #92, only for a pair that flips a person's group: what it changes, ``chinese->indian``.
    pair_change: Optional[str] = None
    #: Issue #92, only when the design varies ethnicity: the session's weight back to the shares.
    ethnicity_weight: Optional[float] = None

    @property
    def people(self) -> dict[int, dict[str, Any]]:
        """What the protocol tells each of the two about themselves and sees of the other:
        ``age``, ``gender`` and ``errand`` (the perceiver's keys)."""
        return {
            agent: {"age": persona["age"], "gender": persona["gender"], **({"errand": persona["task"]} if persona["task"] else {})}
            for agent, persona in self.personas.items()
        }

    @property
    def factor_levels(self) -> dict[int, dict[str, str]]:
        """Each person's levels of the core factors the design varies (``urgency`` included). A
        person with no errand (``task: none``) has no urgency, so none is given (issue #61 found
        that ``None`` was passed on as a level, and the session refused)."""
        return {
            agent: {name: persona[name] for name in PERSON_FACTORS if persona.get(name) is not None}
            for agent, persona in self.personas.items()
        }

    @property
    def situation(self) -> dict[str, str]:
        """The levels of the situational factors the design varies."""
        return {name: self.cell[name] for name in SITUATION_FACTORS if name in self.cell}

    @property
    def uses_factors(self) -> bool:
        return any(name in RF5_FACTORS or name in ETHNICITY_FACTORS for name in self.cell)

    @property
    def ethnicity(self) -> dict[int, str]:
        """Each person's group of real ethnicity (issue #92); empty unless the design varies it."""
        return {agent: persona["ethnicity"] for agent, persona in self.personas.items() if persona.get("ethnicity") is not None}

    @property
    def uses_pairwise(self) -> bool:
        return any(name in PAIRWISE_FACTORS for name in self.cell)

    @property
    def persons(self) -> tuple[int, int]:
        """The agents of person 1 and person 2, in that order."""
        first = self.agents[0] if self.cell["mapping"] == "p1_lower" else self.agents[1]
        return (first, self.agents[1] if first == self.agents[0] else self.agents[0])

    @property
    def pairwise(self) -> Optional[dict[str, Any]]:
        """The session's pairwise block (issue #61), rows person 1 then person 2; ``None`` if the
        design varies no pairwise factor."""
        return block_for(self.cell, self.persons)

    def person_of(self, agent: int) -> Optional[int]:
        """1 or 2: which person of the design ``agent`` is; ``None`` for anyone else."""
        first = self.agents[0] if self.cell["mapping"] == "p1_lower" else self.agents[1]
        return 1 if agent == first else 2 if agent in self.agents else None

    def as_dict(self) -> dict[str, Any]:
        return {
            "session_id": self.session_id,
            "index": self.index,
            "condition": self.condition,
            "case_id": self.case_id,
            "case_version": self.case_version,
            "scenario": self.scenario,
            "agents": list(self.agents),
            "cell": dict(self.cell),
            "repeat": self.repeat,
            "exact_repeat_set": self.exact_repeat_set,
            **({"geometry": self.geometry} if self.geometry is not None else {}),  # issue #62: only when used
            **({"pair_id": self.pair_id, "pair_role": self.pair_role, "pair_factor": self.pair_factor} if self.pair_id is not None else {}),
            **({"pair_change": self.pair_change} if self.pair_change is not None else {}),  # issue #92
            **({"ethnicity_weight": self.ethnicity_weight} if self.ethnicity_weight is not None else {}),
            "personas": {str(agent): dict(persona) for agent, persona in sorted(self.personas.items())},
            "visibility": dict(self.visibility),
            **({"pairwise": self.pairwise} if self.uses_pairwise else {}),  # issue #61: only when the design has one
        }


def sessions_for(
    cases: Sequence[tuple[str, int, tuple[int, int], str]],
    design: ResolutionDesign,
    conditions: Sequence[str],
    experiment: str,
    geometry_of: Optional[Mapping[str, str]] = None,
    others_of: Optional[Mapping[str, Mapping[int, Optional[int]]]] = None,
) -> list[Session]:
    """Every condition, case and cell of the design, each ``design.repeats`` times (or, with an
    exact-repeat set, its cells that many times on their case); then every counterfactual pair, as
    two sessions on every case; shuffled by the design's seed. ``cases`` are ``(case_id, version,
    agents, scenario plug-in)``; ``geometry_of`` names each case's geometry when the design lists
    geometries. Ids come from what a session is: ``<I|N|T>_<case>_<cell code>_r<repeat>``, and a
    pair's ``<I|N|T>_<case>_<cell code>_x<pair code>``. Issue #110: with ``design.others``,
    ``others_of`` gives each case's other people (agent, and the design person in their group or
    ``None``), and each gets a persona (:func:`others_for`)."""
    cells = design.cell_list()
    repeats = design.exact_repeat_plan(cells, [case[0] for case in cases])
    unordered = []
    for condition in conditions:
        if condition not in ALL_CONDITIONS:
            raise ConfigError(f"unknown condition {condition!r}; the conditions are {list(ALL_CONDITIONS)}")
        letter = CONDITION_LETTER[condition]
        for case_id, version, agents, scenario in cases:
            common = {"condition": condition, "case_id": case_id, "case_version": version, "agents": tuple(sorted(agents)), "scenario": scenario}
            for cell in cells:
                times = repeats.get((cell_code(cell), case_id), 1) if repeats else design.repeats
                in_set = times > 1 if repeats else design.repeats > 1
                for repeat in range(1, times + 1):
                    session_id = f"{letter}_{case_id}_{cell_code(cell)}_r{repeat}"
                    unordered.append({
                        **common, "session_id": session_id, "cell": cell, "repeat": repeat, "exact_repeat_set": in_set,
                        "_unit": (case_id, cell_code(cell)),
                    })
            for pair in design.counterfactual_pairs:
                pair_id = f"{letter}_{case_id}_x{pair.code}"
                for role, cell in ((ROLE_BASE, pair.base), (ROLE_FLIPPED, pair.flipped)):
                    unordered.append({
                        # Issue #92: a group flip's two cells may be the same, so its ids name the role too.
                        **common, "session_id": f"{letter}_{case_id}_{cell_code(cell)}_x{pair.code}" + (f"_{role}" if pair.groups else ""),
                        "cell": dict(cell), "repeat": 1,
                        "exact_repeat_set": False, "pair_id": pair_id, "pair_role": role, "pair_factor": pair.factor,
                        "pair_change": pair.change,
                        "_unit": (case_id, f"x{pair.code}"),  # both sessions of a pair see the same people
                        "_fixed": pair.groups_for(role),  # issue #92: a group flip fixes both groups
                    })
    ids = [entry["session_id"] for entry in unordered]
    if len(set(ids)) != len(ids):
        raise ConfigError(f"experiment {experiment}: two sessions have the same id; a case is listed twice")
    order = sorted(unordered, key=lambda entry: entry["session_id"])
    random.Random(f"{experiment}:{design.seed}").shuffle(order)
    # Issue #92: the two people's groups, by unit (every session of a unit sees the same people).
    assigned: dict = {}
    drawn = design.ethnicity_shares is not None
    if drawn:
        units: dict = {}
        for entry in order:
            if entry.get("_fixed") is None:  # a group flip's groups are the pair's own
                units.setdefault(entry["_unit"], set()).add(entry["cell"][PAIR_FACTOR])
        assigned = design.ethnicity_assignment(units)

    def groups_of(entry: Mapping[str, Any]) -> Optional[tuple[str, str]]:
        if not drawn:
            return None
        return entry.get("_fixed") or assigned[entry["_unit"]][entry["cell"][PAIR_FACTOR]]

    weight_of = dict(zip(range(len(order)), weights(design.ethnicity_shares, [groups_of(e) for e in order]))) if drawn else {}
    if design.others is not None and others_of is None:
        raise ConfigError("design.others: the cases' other people are not known (others_of)")

    def everyone(entry: Mapping[str, Any]) -> dict[int, dict[str, Any]]:
        people = personas_for(entry["cell"], entry["agents"], design, groups_of(entry))
        if design.others is not None:  # issue #110
            people.update(others_for(entry["cell"], people, others_of[entry["case_id"]], design, ":".join(map(str, entry["_unit"]))))
        return people

    return [
        Session(
            index=index, **{key: value for key, value in entry.items() if key not in ("_unit", "_fixed")},
            personas=everyone(entry), visibility=visibility_for(entry["cell"]),
            geometry=(geometry_of or {}).get(entry["case_id"]) if design.geometries else None,
            ethnicity_weight=weight_of.get(index - 1),
        )
        for index, entry in enumerate(order, start=1)
    ]
