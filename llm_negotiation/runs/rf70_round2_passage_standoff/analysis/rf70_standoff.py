"""Issue #190 (RF-70): RF-68's 128 sessions with the stand-off re-ask on (thinking off), against RF-68.

The two runs hold the same sessions (RF-68's config but for the name, the cap and `protocol.standoff_reask_s` 1.0;
`tests/test_rf70_standoff_reask.py` checks it). `python -m analysis.compare` gives the gate's 32 design sessions; this
script adds:

1. the `plan_only` outcome and the run's end of all 128 sessions in each run, and the paired table over all 128;
2. how often the stand-off re-ask fired (decision points logging `standoff`, alone or with other reasons), and the
   outcome of the sessions where it fired, beside the same sessions in RF-68;
3. run-level deadlocks with no decision point after the first two (RF-69's gap) in each run;
4. what the agents planned at a stand-off re-ask (RF-68's first-plan classes).

No model call. From the repository root:

    python llm_negotiation/runs/rf70_round2_passage_standoff/analysis/rf70_standoff.py

writes `rf70_standoff.md` beside this file.
"""
from __future__ import annotations

import collections
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN = HERE.parent
RF68 = RUN.parent / "rf68_round2_passage_from_ends"
STOP_MPS = 0.3


def true(row: dict, col: str) -> bool:
    return row.get(col) in ("True", "true", "1")


def outcome(row: dict) -> str:
    for name, col in (("resolved", "resolved_plan_only"), ("collision", "collision_plan_only"),
                      ("deadlock", "deadlock_plan_only"), ("near miss", "near_miss_plan_only")):
        if true(row, col):
            return name
    return "other"


def kind(steps: list | None) -> str:
    if steps is None:
        return "unreadable"
    if any("back_up_m" in s for s in steps):
        return "backs up"
    aside = any(s.get("sidestep") or s.get("turn") for s in steps)
    stops = any(s.get("speed_mps") is not None and s["speed_mps"] <= STOP_MPS for s in steps)
    if aside:
        return "moves aside and waits" if stops else "moves aside, keeps moving"
    return "stopped without moving aside" if stops else "walks on"


def mcnemar(b: int, c: int) -> float:
    n, k = b + c, min(b, c)
    if not n:
        return 1.0
    pk = math.comb(n, k) / 2 ** n
    return min(1.0, sum(math.comb(n, i) / 2 ** n for i in range(n + 1) if math.comb(n, i) / 2 ** n <= pk * (1 + 1e-9)))


def sessions(folder: Path) -> dict[str, dict]:
    found = {}
    for f in sorted((folder / "sessions").glob("*.json")):
        s = json.loads(f.read_text(encoding="utf-8"))
        found[s["session_id"]] = s
    return found


def main() -> None:
    rows = {name: {r["session_id"]: r for r in csv.DictReader((folder / "outcomes.csv").open(encoding="utf-8"))
                   if r["outcome"] == "completed"} for name, folder in (("RF-68", RF68), ("RF-70", RUN))}
    recs = {"RF-68": sessions(RF68), "RF-70": sessions(RUN)}
    common = sorted(set(rows["RF-68"]) & set(rows["RF-70"]))
    out = ["# RF-70 against RF-68: the stand-off re-ask on the passage (thinking off)", "",
           f"From both runs' `outcomes.csv` and sessions, by `rf70_standoff.py` (no model call). Sessions completed in both: "
           f"{len(common)}. The gate's 32 design sessions are in `compare_rf68_round2_passage_from_ends_silent.md`.", "",
           "## 1. Outcomes, all sessions", "", "| `plan_only` | RF-68 | RF-70 |", "| --- | --- | --- |"]
    for o in ("resolved", "collision", "deadlock", "near miss", "other"):
        a, b = (sum(outcome(rows[n][s]) == o for s in common) for n in ("RF-68", "RF-70"))
        if a or b:
            out.append(f"| {o} | {a} | {b} |")
    out += ["", "| The run's end | RF-68 | RF-70 |", "| --- | --- | --- |"]
    ends = {n: collections.Counter((recs[n][s]["encounter"].get("end") or {}).get("reason") for s in common) for n in recs}
    for e in sorted(set(ends["RF-68"]) | set(ends["RF-70"])):
        out.append(f"| {e} | {ends['RF-68'][e]} | {ends['RF-70'][e]} |")
    res = {n: {s for s in common if outcome(rows[n][s]) == "resolved"} for n in rows}
    both, only68, only70 = len(res["RF-68"] & res["RF-70"]), len(res["RF-68"] - res["RF-70"]), len(res["RF-70"] - res["RF-68"])
    out += ["", "Paired, resolved in `plan_only`:", "", "| | resolved in RF-70 | not resolved in RF-70 |", "| --- | --- | --- |",
            f"| resolved in RF-68 | {both} | {only68} |",
            f"| not resolved in RF-68 | {only70} | {len(common) - both - only68 - only70} |", "",
            f"McNemar's exact test (two-sided) on the {only68 + only70} sessions that changed: p = {mcnemar(only68, only70):.3g} "
            "(over 4 repeats of 32 cells, so not independent draws)."]

    fired = {s: [p for p in recs["RF-70"][s]["decision_points"] if "standoff" in p["trigger_reasons"]] for s in common}
    with_it = [s for s in common if fired[s]]
    alone = sum(p["trigger_reasons"] == ["standoff"] for s in common for p in fired[s])
    total = sum(len(v) for v in fired.values())
    out += ["", "## 2. The stand-off re-ask", "",
            f"Decision points logging `standoff`: **{total}** in **{len(with_it)}** sessions; {alone} with no other reason "
            "(asked only because of it). Their sessions' `plan_only` outcome, and the same sessions in RF-68:", "",
            "| Outcome | RF-70, sessions with a stand-off re-ask | RF-68, the same sessions |", "| --- | --- | --- |"]
    for o in ("resolved", "collision", "deadlock", "near miss", "other"):
        a = sum(outcome(rows["RF-70"][s]) == o for s in with_it)
        b = sum(outcome(rows["RF-68"][s]) == o for s in with_it)
        if a or b:
            out.append(f"| {o} | {a} | {b} |")
    plans = collections.Counter()
    for s in with_it:
        for p in fired[s]:
            steps = (p.get("parsed") or {}).get("steps") if p.get("parsed") else None
            plans[kind(steps)] += 1
    out += ["", "What the agents planned when asked at a stand-off (RF-68's first-plan classes):", "",
            "| Plan | Decision points |", "| --- | --- |"]
    for k, v in plans.most_common():
        out.append(f"| {k} | {v} |")

    out += ["", "## 3. Deadlocks nobody was asked about", "",
            "Run-level deadlocks with no decision point after the first two (RF-69: 12 of 48).", "",
            "| Run | Run-level deadlocks | With only the first two decision points |", "| --- | --- | --- |"]
    for n in recs:
        dead = [s for s in common if (recs[n][s]["encounter"].get("end") or {}).get("reason") == "deadlock"]
        out.append(f"| {n} | {len(dead)} | {sum(len(recs[n][s]['decision_points']) <= 2 for s in dead)} |")
    dps = {n: sum(len(recs[n][s]["decision_points"]) for s in common) for n in recs}
    out += ["", f"Decision points over all sessions: RF-68 {dps['RF-68']}, RF-70 {dps['RF-70']} "
            f"({dps['RF-68'] / len(common):.1f} and {dps['RF-70'] / len(common):.1f} a session)."]
    (HERE / "rf70_standoff.md").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
