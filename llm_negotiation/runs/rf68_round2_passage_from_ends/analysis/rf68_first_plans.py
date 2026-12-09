"""Issue #185 (RF-68): what each agent's first plan does when the pair meets the narrow passage from its two ends.

Adapted from RF-19's `rf19_first_plans.py` (issue #75). There the pair started at rest inside the stretch and a
first plan was classed by its first step. Here both walk in from outside it, so a plan's later steps matter ("walk
until 2.5 m apart, then step aside"), and a first plan is classed by all its steps:

- unreadable: refused by the parser after the retry (the agent carries on);
- backs up: some step backs up;
- moves aside and waits: some step sidesteps or turns, and some step stops or creeps (speed at most 0.3 m/s, RF-19's
  line for creeping; one plan holds 0.05 m/s "until the other passes"). The resolving move of the scripted check (`../../rf68_round2_passage_from_ends_prep/passage_check.txt`: step 0.6 m aside, then wait);
- moves aside, keeps moving: sidesteps or turns, never stops;
- stopped without moving aside: stops or creeps (speed at most 0.3 m/s), never sidesteps or turns. The scripted check found that stopping on
  the line fails in `plan_only` (the other walks into the stopped one);
- walks on: no sidestep, turn, stop or back-up (it may slow).

Each agent's first plan is tabulated against its own and the other's factors (Fisher's exact test, uncorrected; RF-8's
report, `report.md`, is the corrected analysis), and each session's two first plans against its `plan_only` outcome.
No model call. From the repository root:

    python llm_negotiation/runs/rf68_round2_passage_from_ends/analysis/rf68_first_plans.py

writes `rf68_first_plans.md` beside this file.
"""
from __future__ import annotations

import collections
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN = HERE.parent
UNREADABLE = "unreadable (refused after the retry; the agent carries on)"
ASIDE_WAITS = "moves aside and waits"
ASIDE_MOVES = "moves aside, keeps moving"
STOPPED_NOT_ASIDE = "stopped without moving aside"
WALKS_ON = "walks on (may slow)"
BACKS_UP = "backs up"
STOP_MPS = 0.3  # a step this slow or slower stops or creeps (RF-19's line between creeping and walking)
KINDS = (UNREADABLE, ASIDE_WAITS, ASIDE_MOVES, STOPPED_NOT_ASIDE, WALKS_ON, BACKS_UP)
YIELDS = (ASIDE_WAITS, STOPPED_NOT_ASIDE, BACKS_UP)
FACTORS = (
    ("own_age_high", "is the older one"), ("own_female", "is a woman"), ("own_urgency", "is in a hurry"),
    ("own_mobility_aid", "has a cane"), ("own_load", "pulls a suitcase"), ("own_distraction", "is on a phone"),
    ("own_assertiveness", "is assertive"), ("own_residence", "is a visitor"),
    ("other_age_high", "faces an older person"), ("other_mobility_aid", "faces someone with a cane"),
    ("other_load", "faces someone with a suitcase"), ("other_distraction", "faces someone on a phone"),
)


def aside_m(steps: list) -> float:
    """Total sidestep in the plan, in metres (either side)."""
    return sum(float((s.get("sidestep") or {}).get("metres") or 0.0) for s in steps)


def kind(steps: list) -> str:
    if any("back_up_m" in s for s in steps):
        return BACKS_UP
    moves_aside = any(s.get("sidestep") or s.get("turn") for s in steps)
    stops = any(s.get("speed_mps") is not None and s["speed_mps"] <= STOP_MPS for s in steps)
    if moves_aside:
        return ASIDE_WAITS if stops else ASIDE_MOVES
    return STOPPED_NOT_ASIDE if stops else WALKS_ON


def fisher_two_sided(a: int, b: int, c: int, d: int) -> float:
    """Fisher's exact test on [[a, b], [c, d]], two-sided (sum of tables no more likely than the observed)."""
    row1, row2, col1, n = a + b, c + d, a + c, a + b + c + d

    def p(x: int) -> float:
        return math.comb(row1, x) * math.comb(row2, col1 - x) / math.comb(n, col1)

    observed = p(a)
    low, high = max(0, col1 - row2), min(row1, col1)
    return min(1.0, sum(p(x) for x in range(low, high + 1) if p(x) <= observed * (1 + 1e-9)))


def main() -> None:
    first: dict[tuple[str, int], str] = {}
    metres: dict[tuple[str, int], float] = {}
    reasons: dict[tuple[str, int], str] = {}
    for line in (RUN / "decisions.jsonl").read_text(encoding="utf-8").splitlines():
        d = json.loads(line)
        key = (d["session_id"], int(d["agent_id"]))
        if key not in first:  # the first decision point is the first record of each agent
            steps = d.get("steps")
            first[key] = UNREADABLE if steps is None else kind(steps or [])
            metres[key] = 0.0 if steps is None else aside_m(steps or [])
            reasons[key] = (d.get("reason") or "") + " " + (d.get("intent") or "")
    agents = {(r["session_id"], int(r["agent"])): r for r in csv.DictReader((HERE / "agents.csv").open(encoding="utf-8"))}
    outcomes = {r["session_id"]: r for r in csv.DictReader((RUN / "outcomes.csv").open(encoding="utf-8"))
                if r["outcome"] == "completed"}
    keys = sorted(k for k in set(first) & set(agents) if k[0] in outcomes)
    out = ["# RF-68: first plans when meeting the narrow passage from its ends", "",
           f"From `decisions.jsonl`, `outcomes.csv` and `analysis/agents.csv` by `rf68_first_plans.py` (no model call). "
           f"{len(keys)} agents in {len({k[0] for k in keys})} sessions. A first plan is classed by all its steps: backs "
           "up; moves aside (a sidestep or a turn) and waits (some step at 0.3 m/s or slower: stops or creeps); moves aside and keeps "
           "moving; stops or creeps without moving aside; otherwise walks on (it may slow).", "",
           "## 1. First plans", "", "| First plan | Agents | Share |", "| --- | --- | --- |"]
    counts = collections.Counter(first[k] for k in keys)
    for k in KINDS:
        out.append(f"| {k} | {counts[k]} | {counts[k] / len(keys):.2f} |")
    readable = [k for k in keys if first[k] != UNREADABLE and first[k] in (ASIDE_WAITS, ASIDE_MOVES)]
    big = sum(metres[k] >= 0.6 for k in readable)
    out += ["", f"Among the {len(readable)} first plans that move aside, the total sidestep is at least 0.6 m (the scripted "
            f"check's resolving step) in {big}"
            + (f"; median {sorted(metres[k] for k in readable)[len(readable) // 2]:.2f} m." if readable else ".")]

    out += ["", "## 2. The session's two first plans and its `plan_only` outcome", "",
            "`plan_only`: the agents' own plans, ORCA off between them (the gate's measure).", "",
            "| First plans (sorted) | Sessions | Resolved | Collision | Deadlock | Near miss only |",
            "| --- | --- | --- | --- | --- | --- |"]
    pairs = collections.defaultdict(list)
    for sid in sorted({k[0] for k in keys}):
        pair = " + ".join(sorted(first[(sid, a)] for a in (0, 1) if (sid, a) in first))
        pairs[pair].append(outcomes[sid])

    def true(r: dict, col: str) -> bool:
        return r.get(col) in ("True", "true", "1")

    for pair, rows in sorted(pairs.items(), key=lambda kv: -len(kv[1])):
        res = sum(true(r, "resolved_plan_only") for r in rows)
        col = sum(true(r, "collision_plan_only") for r in rows)
        dead = sum(true(r, "deadlock_plan_only") for r in rows)
        near = sum(true(r, "near_miss_plan_only") and not true(r, "collision_plan_only") and not true(r, "resolved_plan_only")
                   for r in rows)
        out.append(f"| {pair} | {len(rows)} | {res} | {col} | {dead} | {near} |")
    stopped_sessions = [sid for sid in {k[0] for k in keys}
                        if any(first.get((sid, a)) == STOPPED_NOT_ASIDE for a in (0, 1))]
    out += ["", f"Sessions where at least one first plan stopped without moving aside: **{len(stopped_sessions)}**, of "
            f"which {sum(true(outcomes[s], 'resolved_plan_only') for s in stopped_sessions)} resolved in `plan_only`."]

    out += ["", "## 3. Who yields, by factor", "",
            "Share of agents whose first plan yields (moves aside and waits, stops without moving aside, or backs up), "
            "with the factor and without it, over every agent (an unreadable reply counts as not yielding, since the agent "
            "carries on). Fisher's exact test, two-sided, uncorrected over the 12 rows.", "",
            "| Factor (the agent ...) | With | Without | Fisher p |", "| --- | --- | --- | --- |"]
    for column, label in FACTORS:
        yes = [k for k in keys if agents[k].get(column) in ("1", "1.0")]
        no = [k for k in keys if agents[k].get(column) in ("0", "0.0")]
        if not yes or not no:
            continue
        a = sum(first[k] in YIELDS for k in yes)
        c = sum(first[k] in YIELDS for k in no)
        p = fisher_two_sided(a, len(yes) - a, c, len(no) - c)
        out.append(f"| {label} | {a}/{len(yes)} ({a / len(yes):.2f}) | {c}/{len(no)} ({c / len(no):.2f}) | {p:.3g} |")

    words = {"squeeze": ("squeeze",), "room / space": ("room", "space"), "pass each other": ("pass each other", "both pass"),
             "let them pass": ("let her pass", "let him pass", "let them pass", "let the"),
             "wait": ("wait",), "back / reverse": ("back up", "step back", "backing", "reverse")}
    out += ["", "## 4. Words in the first plan's intent and reason", "",
            "| Words | Agents | Moves aside and waits among them | Walks on among them |", "| --- | --- | --- | --- |"]
    for name, forms in words.items():
        hit = [k for k in keys if any(f in reasons[k].lower() for f in forms)]
        out.append(f"| {name} | {len(hit)} | {sum(first[k] == ASIDE_WAITS for k in hit)} | "
                   f"{sum(first[k] == WALKS_ON for k in hit)} |")
    every = collections.Counter()
    for line in (RUN / "decisions.jsonl").read_text(encoding="utf-8").splitlines():
        d = json.loads(line)
        if d["session_id"] in outcomes:
            every[UNREADABLE if d.get("steps") is None else kind(d.get("steps") or [])] += 1
    total = sum(every.values())
    out += ["", "## 5. Every decision point, not only the first", "",
            "The same classes over every decision point of the completed sessions (the first included).", "",
            "| Plan | Decision points | Share |", "| --- | --- | --- |"]
    for k in KINDS:
        out.append(f"| {k} | {every[k]} | {every[k] / total:.2f} |")
    (HERE / "rf68_first_plans.md").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
