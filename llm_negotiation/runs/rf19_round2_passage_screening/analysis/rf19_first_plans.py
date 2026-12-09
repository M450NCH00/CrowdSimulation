"""Issue #75 (RF-19): what each agent's first plan does in the narrow passage, and with which factors.

Every session of the run collided, so the outcome columns say little. This classifies each agent's first plan
(its first decision point, the steps as finally accepted) and tabulates it by the agent's own factors and the
other's, as told. Descriptive: Fisher's exact test per factor, uncorrected (RF-8's report, `report.md`, is the
corrected analysis). No model call. From the repository root:

    python llm_negotiation/runs/rf19_round2_passage_screening/analysis/rf19_first_plans.py

writes `rf19_first_plans.md` beside this file.
"""
from __future__ import annotations

import collections
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN = HERE.parent
KINDS = ("unreadable (refused after the retry; the agent carries on)", "walks on", "creeps (0 < speed <= 0.3)", "holds still", "backs up")
UNREADABLE = KINDS[0]
FACTORS = (
    ("own_age_high", "is the older one"), ("own_female", "is a woman"), ("own_urgency", "is in a hurry"),
    ("own_mobility_aid", "has a cane"), ("own_load", "pulls a suitcase"), ("own_distraction", "is on a phone"),
    ("own_assertiveness", "is assertive"), ("own_residence", "is a visitor"),
    ("other_age_high", "faces an older person"), ("other_mobility_aid", "faces someone with a cane"),
    ("other_load", "faces someone with a suitcase"), ("other_distraction", "faces someone on a phone"),
)


def kind(steps: list) -> str:
    first = steps[0] if steps else {}
    if "back_up_m" in first:
        return "backs up"
    speed = first.get("speed_mps")
    if speed is None:
        return "walks on"
    if speed == 0:
        return "holds still"
    return "creeps (0 < speed <= 0.3)" if speed <= 0.3 else "walks on"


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
    reasons: dict[tuple[str, int], str] = {}
    for line in (RUN / "decisions.jsonl").read_text(encoding="utf-8").splitlines():
        d = json.loads(line)
        key = (d["session_id"], int(d["agent_id"]))
        if key not in first:  # the first decision point is the first record of each agent
            first[key] = UNREADABLE if d.get("steps") is None else kind(d.get("steps") or [])
            reasons[key] = (d.get("reason") or "") + " " + (d.get("intent") or "")
    agents = {(r["session_id"], int(r["agent"])): r for r in csv.DictReader((HERE / "agents.csv").open(encoding="utf-8"))}
    keys = sorted(set(first) & set(agents))
    out = ["# RF-19: first plans in the narrow passage", "",
           f"From `decisions.jsonl` and `analysis/agents.csv` by `rf19_first_plans.py` (no model call). {len(keys)} agents "
           f"in {len({k[0] for k in keys})} sessions. A first plan is classed by its first step: backs up; holds still "
           "(speed 0); creeps (above 0, at most 0.3 m/s); otherwise walks on.", "",
           "## 1. First plans", "", "| First plan | Agents | Share |", "| --- | --- | --- |"]
    counts = collections.Counter(first[k] for k in keys)
    for k in KINDS:
        out.append(f"| {k} | {counts[k]} | {counts[k] / len(keys):.2f} |")
    sessions = collections.defaultdict(list)
    for k in keys:
        sessions[k[0]].append(first[k])
    both_still = sum(1 for v in sessions.values() if all(x in ("holds still", "backs up") for x in v))
    one_walks = sum(1 for v in sessions.values() if any(x == "walks on" for x in v))
    one_unreadable = sum(1 for v in sessions.values() if any(x == UNREADABLE for x in v))
    out += ["", f"Sessions where neither walks on or creeps: **{both_still} of {len(sessions)}**. Sessions where at least "
            f"one walks on: {one_walks} of {len(sessions)}. Sessions with at least one unreadable first reply: {one_unreadable} of "
            f"{len(sessions)}.", "",
            "## 2. Who holds still or backs up, by factor", "",
            "Share of agents whose first plan holds still or backs up, with the factor and without it, over every agent "
            "(an unreadable reply counts as not holding still, since the agent carries on). Fisher's exact test, "
            "two-sided, uncorrected over the 12 rows.", "",
            "| Factor (the agent ...) | With | Without | Fisher p |", "| --- | --- | --- | --- |"]
    for column, label in FACTORS:
        yes = [k for k in keys if agents[k].get(column) in ("1", "1.0")]
        no = [k for k in keys if agents[k].get(column) in ("0", "0.0")]
        if not yes or not no:
            continue
        a = sum(first[k] in ("holds still", "backs up") for k in yes)
        c = sum(first[k] in ("holds still", "backs up") for k in no)
        p = fisher_two_sided(a, len(yes) - a, c, len(no) - c)
        out.append(f"| {label} | {a}/{len(yes)} ({a / len(yes):.2f}) | {c}/{len(no)} ({c / len(no):.2f}) | {p:.3g} |")
    words = {"squeeze": ("squeeze",), "room / space": ("room", "space"), "pass each other": ("pass each other", "both pass"),
             "let them pass": ("let her pass", "let him pass", "let them pass", "let the"), "back / reverse": ("back up", "step back", "backing", "reverse")}
    out += ["", "## 3. Words in the first plan's intent and reason", "", "| Words | Agents | Walks on among them |", "| --- | --- | --- |"]
    for name, forms in words.items():
        hit = [k for k in keys if any(f in reasons[k].lower() for f in forms)]
        walks = sum(first[k] == "walks on" for k in hit)
        out.append(f"| {name} | {len(hit)} | {walks} |")
    (HERE / "rf19_first_plans.md").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
