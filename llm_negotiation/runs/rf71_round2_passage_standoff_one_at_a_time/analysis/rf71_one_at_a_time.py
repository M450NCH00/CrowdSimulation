"""Issue #193 (RF-71): RF-70's 128 sessions with re-asks one at a time as well, against RF-70 and RF-68.

The three runs hold the same sessions: RF-68's config, RF-70's adds `protocol.standoff_reask_s` 1.0, RF-71's adds
`protocol.reask_one_at_a_time: true` and `reask_delay_s` 1.0 (`tests/test_rf71_standoff_one_at_a_time.py` checks it).
`python -m analysis.compare` gives the gate's 32 design sessions; this script adds:

1. the `plan_only` outcome and the run's end of all 128 sessions in each run, and the paired tables of RF-71 against
   RF-70 and against RF-68 over all 128;
2. how often the stand-off re-ask fired in RF-70 and RF-71, and the outcome of the sessions where it fired;
3. what the two people planned at a stand-off: the agent asked at the stand-off, and the other's next decision point
   within 1.5 s (at the same moment in RF-70, 1 s later in RF-71, having seen the first one's move);
4. run-level deadlocks with no decision point after the first two (RF-69's gap) in each run.

No model call. From the repository root:

    python llm_negotiation/runs/rf71_round2_passage_standoff_one_at_a_time/analysis/rf71_one_at_a_time.py

writes `rf71_one_at_a_time.md` beside this file.
"""
from __future__ import annotations

import collections
import csv
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN = HERE.parent
RUNS = {"RF-68": RUN.parent / "rf68_round2_passage_from_ends",
        "RF-70": RUN.parent / "rf70_round2_passage_standoff",
        "RF-71": RUN}
STOP_MPS = 0.3
PARTNER_WINDOW_S = 1.5
GOES = {"walks on", "moves aside, keeps moving"}
WAITS = {"moves aside and waits", "stopped without moving aside", "backs up"}


def true(row: dict, col: str) -> bool:
    return row.get(col) in ("True", "true", "1")


def outcome(row: dict) -> str:
    for name, col in (("resolved", "resolved_plan_only"), ("collision", "collision_plan_only"),
                      ("deadlock", "deadlock_plan_only"), ("near miss", "near_miss_plan_only")):
        if true(row, col):
            return name
    return "other"


def kind(point: dict) -> str:
    steps = (point.get("parsed") or {}).get("steps") if point.get("parsed") else None
    if steps is None:
        return "unreadable"
    if any("back_up_m" in s for s in steps):
        return "backs up"
    aside = any(s.get("sidestep") or s.get("turn") for s in steps)
    stops = any(s.get("speed_mps") is not None and s["speed_mps"] <= STOP_MPS for s in steps)
    if aside:
        return "moves aside and waits" if stops else "moves aside, keeps moving"
    return "stopped without moving aside" if stops else "walks on"


def move(k: str) -> str:
    return "goes" if k in GOES else "waits" if k in WAITS else "unreadable"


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


def standoffs(rec: dict) -> list[tuple[dict, dict | None]]:
    """Each stand-off: the first point logging `standoff`, and the partner's next point within the window."""
    points = rec["decision_points"]
    used, found = set(), []
    for i, p in enumerate(points):
        if i in used or "standoff" not in p["trigger_reasons"]:
            continue
        used.add(i)
        partner = None
        for j, q in enumerate(points):
            if j not in used and q["agent_id"] != p["agent_id"] and p["time_s"] - 1e-9 <= q["time_s"] <= p["time_s"] + PARTNER_WINDOW_S:
                partner = q
                used.add(j)
                break
        found.append((p, partner))
    return found


def paired(out: list[str], rows: dict, base: str, new: str, common: list[str]) -> None:
    res = {n: {s for s in common if outcome(rows[n][s]) == "resolved"} for n in (base, new)}
    both, only_b, only_n = len(res[base] & res[new]), len(res[base] - res[new]), len(res[new] - res[base])
    out += ["", f"Paired, resolved in `plan_only`, {new} against {base}:", "",
            f"| | resolved in {new} | not resolved in {new} |", "| --- | --- | --- |",
            f"| resolved in {base} | {both} | {only_b} |",
            f"| not resolved in {base} | {only_n} | {len(common) - both - only_b - only_n} |", "",
            f"McNemar's exact test (two-sided) on the {only_b + only_n} sessions that changed: p = {mcnemar(only_b, only_n):.3g} "
            "(over 4 repeats of 32 cells, so not independent draws)."]


def main() -> None:
    rows = {n: {r["session_id"]: r for r in csv.DictReader((f / "outcomes.csv").open(encoding="utf-8"))
                if r["outcome"] == "completed"} for n, f in RUNS.items()}
    recs = {n: sessions(f) for n, f in RUNS.items()}
    common = sorted(set.intersection(*(set(r) for r in rows.values())))
    names = list(RUNS)
    out = ["# RF-71 against RF-70 and RF-68: the stand-off re-ask with re-asks one at a time (thinking off)", "",
           f"From the three runs' `outcomes.csv` and sessions, by `rf71_one_at_a_time.py` (no model call). Sessions completed "
           f"in all three: {len(common)}. The gate's 32 design sessions are in `compare_rf70_round2_passage_standoff_silent.md` "
           "and `compare_rf68_round2_passage_from_ends_silent.md`.", "",
           "## 1. Outcomes, all sessions", "", "| `plan_only` | " + " | ".join(names) + " |", "| --- | --- | --- | --- |"]
    for o in ("resolved", "collision", "deadlock", "near miss", "other"):
        c = [sum(outcome(rows[n][s]) == o for s in common) for n in names]
        if any(c):
            out.append(f"| {o} | " + " | ".join(map(str, c)) + " |")
    out += ["", "| The run's end | " + " | ".join(names) + " |", "| --- | --- | --- | --- |"]
    ends = {n: collections.Counter((recs[n][s]["encounter"].get("end") or {}).get("reason") for s in common) for n in names}
    for e in sorted(set().union(*ends.values()), key=str):
        out.append(f"| {e} | " + " | ".join(str(ends[n][e]) for n in names) + " |")
    paired(out, rows, "RF-70", "RF-71", common)
    paired(out, rows, "RF-68", "RF-71", common)

    out += ["", "## 2. The stand-off re-ask", "",
            "| | RF-70 | RF-71 |", "| --- | --- | --- |"]
    fired = {n: {s: [p for p in recs[n][s]["decision_points"] if "standoff" in p["trigger_reasons"]] for s in common}
             for n in ("RF-70", "RF-71")}
    with_it = {n: [s for s in common if fired[n][s]] for n in fired}
    out.append("| decision points logging `standoff` | " + " | ".join(str(sum(len(v) for v in fired[n].values())) for n in fired) + " |")
    out.append("| of them with no other reason | " + " | ".join(
        str(sum(p["trigger_reasons"] == ["standoff"] for v in fired[n].values() for p in v)) for n in fired) + " |")
    out.append("| sessions where it fired | " + " | ".join(str(len(with_it[n])) for n in fired) + " |")
    out += ["", "The `plan_only` outcome of the sessions where it fired:", "",
            "| Outcome | RF-70 | RF-71 |", "| --- | --- | --- |"]
    for o in ("resolved", "collision", "deadlock", "near miss", "other"):
        c = [sum(outcome(rows[n][s]) == o for s in with_it[n]) for n in fired]
        if any(c):
            out.append(f"| {o} | " + " | ".join(map(str, c)) + " |")

    out += ["", "## 3. What the two people planned at a stand-off", "",
            f"A stand-off: the first decision point logging `standoff`, and the other person's next decision point within "
            f"{PARTNER_WINDOW_S} s (at the same moment in RF-70; in RF-71 the second is asked 1 s after the first, having seen "
            "the first one's move). \"Goes\": walks on, or moves aside and keeps moving; \"waits\": stops, with or without "
            "moving aside, or backs up (RF-68's first-plan classes).", "",
            "| First asked, then the other | RF-70 | RF-71 |", "| --- | --- | --- |"]
    pairs = {n: collections.Counter() for n in fired}
    for n in fired:
        for s in with_it[n]:
            for p, q in standoffs(recs[n][s]):
                pairs[n][(move(kind(p)), move(kind(q)) if q else "not asked")] += 1
    for key in sorted(set(pairs["RF-70"]) | set(pairs["RF-71"])):
        out.append(f"| {key[0]}, then {key[1]} | {pairs['RF-70'][key]} | {pairs['RF-71'][key]} |")
    out.append("| **stand-offs** | " + " | ".join(str(sum(pairs[n].values())) for n in fired) + " |")
    unread = {n: sum(1 for v in fired[n].values() for p in v if p.get("parse_error")) for n in fired}
    out += ["", f"Unreadable replies at a `standoff` decision point: RF-70 {unread['RF-70']}, RF-71 {unread['RF-71']}."]

    out += ["", "## 4. Deadlocks nobody was asked about", "",
            "Run-level deadlocks with no decision point after the first two (RF-69: 12 of 48).", "",
            "| Run | Run-level deadlocks | With only the first two decision points |", "| --- | --- | --- |"]
    for n in names:
        dead = [s for s in common if (recs[n][s]["encounter"].get("end") or {}).get("reason") == "deadlock"]
        out.append(f"| {n} | {len(dead)} | {sum(len(recs[n][s]['decision_points']) <= 2 for s in dead)} |")
    dps = {n: sum(len(recs[n][s]["decision_points"]) for s in common) for n in names}
    out += ["", "Decision points over all sessions: " + ", ".join(
        f"{n} {dps[n]} ({dps[n] / len(common):.1f} a session)" for n in names) + "."]
    errs = {n: sum(1 for s in common for p in recs[n][s]["decision_points"] if p.get("parse_error")) for n in names}
    out += ["", "Unreadable decision points over all sessions: " + ", ".join(f"{n} {errs[n]}" for n in names) + "."]
    (HERE / "rf71_one_at_a_time.md").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
