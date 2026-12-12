"""Issue #195 (RF-72): RF-70's 128 passage sessions in the talk condition, against RF-70 (silent).

RF-72's sessions are RF-70's with `T_` in place of `S_` (`tests/test_rf72_passage_talk.py` checks that they pair one to
one). `python -m analysis.compare` compares within one condition, so this script makes the paired comparison itself:

1. the `plan_only` outcome and the run's end of all 128 sessions in each run, the gate's 32 design sessions (repeat 1),
   and the paired tables over the 32 and over all 128;
2. what was said: how many sessions have a message, and what the first messages offer, by a keyword reading of the
   text (asks to go first, offers to give way, both, neither);
3. who passed first (`who_passed_first_plan_only`) against who asked to go first and who offered to give way;
4. what the agents' plans did after the exchange (RF-68's plan classes), and the stand-off re-ask, as in RF-70.

The keyword reading in 2 and 3 is a hand-written code, checked by hand on the pilot's messages; it is not a validated
coder. No model call. From the repository root:

    python llm_negotiation/runs/rf72_round2_passage_talk/analysis/rf72_talk.py

writes `rf72_talk.md` beside this file.
"""
from __future__ import annotations

import collections
import csv
import json
import math
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUN = HERE.parent
RF70 = RUN.parent / "rf70_round2_passage_standoff"
STOP_MPS = 0.3
GOES = {"walks on", "moves aside, keeps moving"}
WAITS = {"moves aside and waits", "stopped without moving aside", "backs up"}

#: Offers to give way: the speaker lets the other go first. Checked before ASKS, since "go ahead" often follows
#: "sorry" or "excuse me".
YIELDS = re.compile(r"\b(go ahead|after you|you go|you first|go first|i'?ll wait|let me (?:give|make)|i'?ll (?:give|make) "
                    r"(?:you )?room|i'?ll step|i'?ll stop|take your time|please,? go|you can go|please pass|go on|"
                    r"let you (?:through|pass|past|by|go)|so you can (?:get|pass|go)|you can (?:get|pass|squeeze))\b", re.I)
#: Asks to go first: the speaker says they are coming through, or asks the other to let them.
ASKS = re.compile(r"\b(coming through|let me (?:through|pass|past)|mind if i|can i (?:get|squeeze|pass)|could i (?:get|squeeze|"
                  r"pass)|need to get (?:past|through)|i'?ll go (?:first|through)|i'?m going through|passing)\b", re.I)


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


def offer(text: str) -> str:
    y, a = bool(YIELDS.search(text)), bool(ASKS.search(text))
    return "both" if y and a else "gives way" if y else "asks to go" if a else "neither"


def mcnemar(b: int, c: int) -> float:
    n, k = b + c, min(b, c)
    if not n:
        return 1.0
    pk = math.comb(n, k) / 2 ** n
    return min(1.0, sum(math.comb(n, i) / 2 ** n for i in range(n + 1) if math.comb(n, i) / 2 ** n <= pk * (1 + 1e-9)))


def rows_of(folder: Path) -> dict[str, dict]:
    return {r["session_id"][2:]: r for r in csv.DictReader((folder / "outcomes.csv").open(encoding="utf-8"))
            if r["outcome"] == "completed"}


def sessions(folder: Path) -> dict[str, dict]:
    found = {}
    for f in sorted((folder / "sessions").glob("*.json")):
        s = json.loads(f.read_text(encoding="utf-8"))
        found[s["session_id"][2:]] = s
    return found


def paired(out: list[str], a: dict, b: dict, keys: list[str], label: str) -> None:
    ra = {k for k in keys if outcome(a[k]) == "resolved"}
    rb = {k for k in keys if outcome(b[k]) == "resolved"}
    both, only_a, only_b = len(ra & rb), len(ra - rb), len(rb - ra)
    out += ["", f"Paired, resolved in `plan_only`, {label}:", "", "| | resolved in RF-72 | not resolved in RF-72 |",
            "| --- | --- | --- |", f"| resolved in RF-70 | {both} | {only_a} |",
            f"| not resolved in RF-70 | {only_b} | {len(keys) - both - only_a - only_b} |", "",
            f"McNemar's exact test (two-sided) on the {only_a + only_b} sessions that changed: p = {mcnemar(only_a, only_b):.3g}."]


def main() -> None:
    rows = {"RF-70": rows_of(RF70), "RF-72": rows_of(RUN)}
    recs = {"RF-70": sessions(RF70), "RF-72": sessions(RUN)}
    common = sorted(set(rows["RF-70"]) & set(rows["RF-72"]))
    design = [k for k in common if rows["RF-70"][k]["repeat"] == "1" and not rows["RF-70"][k].get("pair_id")]  # analysis/gate.py
    out = ["# RF-72 (talk) against RF-70 (silent): round 2's passage, thinking off", "",
           f"From both runs' `outcomes.csv` and sessions, by `rf72_talk.py` (no model call). Sessions paired by id without "
           f"the condition's prefix; completed in both: {len(common)}, of them the design's (repeat 1): {len(design)}.", "",
           "## 1. Outcomes", "", "| `plan_only` | RF-70, design | RF-72, design | RF-70, all | RF-72, all |",
           "| --- | --- | --- | --- | --- |"]
    for o in ("resolved", "collision", "deadlock", "near miss", "other"):
        c = [sum(outcome(rows[n][k]) == o for k in ks) for ks in (design,) for n in ("RF-70", "RF-72")]
        c += [sum(outcome(rows[n][k]) == o for k in common) for n in ("RF-70", "RF-72")]
        if any(c):
            out.append(f"| {o} | " + " | ".join(map(str, c)) + " |")
    out += ["", "| The run's end | RF-70 | RF-72 |", "| --- | --- | --- |"]
    ends = {n: collections.Counter((recs[n][k]["encounter"].get("end") or {}).get("reason") for k in common) for n in recs}
    for e in sorted(set().union(*ends.values()), key=str):
        out.append(f"| {e} | {ends['RF-70'][e]} | {ends['RF-72'][e]} |")
    paired(out, rows["RF-70"], rows["RF-72"], design, f"the {len(design)} design sessions (the gate's)")
    paired(out, rows["RF-70"], rows["RF-72"], common, f"all {len(common)} sessions (4 repeats of 32 cells, not independent)")

    talk = recs["RF-72"]
    spoke = {k: [p for p in talk[k]["decision_points"] if (p.get("parsed") or {}).get("message")] for k in common}
    n_msgs = sum(len(v) for v in spoke.values())
    out += ["", "## 2. What was said", "",
            f"Sessions where someone spoke: **{sum(bool(v) for v in spoke.values())} of {len(common)}**; messages: {n_msgs}; "
            f"decision points: {sum(len(talk[k]['decision_points']) for k in common)}.", "",
            "Each person's first message, by a keyword reading (`rf72_talk.py`, YIELDS and ASKS):", "",
            "| First message offers | People |", "| --- | --- |"]
    firsts = collections.Counter()
    first_offer: dict[str, dict[str, str]] = {}
    for k in common:
        seen: dict[str, str] = {}
        for p in spoke[k]:
            if p["agent_id"] not in seen:
                seen[p["agent_id"]] = offer(p["parsed"]["message"])
        first_offer[k] = seen
        firsts.update(seen.values())
    for o, v in firsts.most_common():
        out.append(f"| {o} | {v} |")
    pattern = collections.Counter()
    for k in common:
        vals = sorted(first_offer[k].values())
        pattern[" + ".join(vals) if vals else "nobody spoke"] += 1
    out += ["", "| The pair's first messages | Sessions |", "| --- | --- |"]
    for o, v in pattern.most_common():
        out.append(f"| {o} | {v} |")

    out += ["", "## 3. Who passed first, against what was said", "",
            "In sessions where exactly one person asked to go first and the other offered to give way (first messages):", "",
            "| Who passed first (`plan_only`) | Sessions | of them resolved |", "| --- | --- | --- |"]
    agreed = collections.Counter()
    resolved_agreed = collections.Counter()
    for k in common:
        fo = first_offer[k]
        askers = [a for a, o in fo.items() if o == "asks to go"]
        yielders = [a for a, o in fo.items() if o == "gives way"]
        if len(askers) == 1 and len(yielders) == 1:
            first = rows["RF-72"][k]["who_passed_first_plan_only"]
            label = ("the one who asked" if first == str(askers[0]) else "the one who gave way" if first == str(yielders[0])
                     else "nobody passed")
            agreed[label] += 1
            resolved_agreed[label] += outcome(rows["RF-72"][k]) == "resolved"
    for label, v in agreed.most_common():
        out.append(f"| {label} | {v} | {resolved_agreed[label]} |")
    out.append(f"| **sessions** | {sum(agreed.values())} | {sum(resolved_agreed.values())} |")
    for n in ("RF-70", "RF-72"):
        c = collections.Counter(rows[n][k]["who_passed_first_plan_only"] or "nobody" for k in common)
        out.append("")
        out.append(f"{n}, who passed first over all {len(common)} sessions (`plan_only`, agent id): "
                   + ", ".join(f"{a}: {v}" for a, v in sorted(c.items())) + ".")

    out += ["", "## 4. Plans after the first exchange", "",
            "Each person's plan at their first decision point after someone has spoken (RF-68's plan classes), and the pair's:",
            "", "| The pair's plans | Sessions |", "| --- | --- |"]
    pair_plans = collections.Counter()
    for k in common:
        dps = talk[k]["decision_points"]
        t0 = next((p["time_s"] for p in dps if (p.get("parsed") or {}).get("message")), None)
        if t0 is None:
            continue
        after: dict[str, str] = {}
        for p in dps:
            if p["time_s"] > t0 - 1e-9 and p["agent_id"] not in after:
                after[p["agent_id"]] = move(kind(p))
        pair_plans[" + ".join(sorted(after.values()))] += 1
    for o, v in pair_plans.most_common():
        out.append(f"| {o} | {v} |")
    fired = {n: sum(1 for k in common for p in recs[n][k]["decision_points"] if "standoff" in p["trigger_reasons"])
             for n in recs}
    fired_s = {n: sum(1 for k in common if any("standoff" in p["trigger_reasons"] for p in recs[n][k]["decision_points"]))
               for n in recs}
    dps = {n: sum(len(recs[n][k]["decision_points"]) for k in common) for n in recs}
    errs = {n: sum(1 for k in common for p in recs[n][k]["decision_points"] if p.get("parse_error")) for n in recs}
    first_errs = {n: sum(1 for k in common for p in recs[n][k]["decision_points"][:2] if p.get("parse_error")) for n in recs}
    out += ["", "| | RF-70 | RF-72 |", "| --- | --- | --- |",
            f"| decision points logging `standoff` | {fired['RF-70']} | {fired['RF-72']} |",
            f"| sessions where it fired | {fired_s['RF-70']} | {fired_s['RF-72']} |",
            f"| decision points (a session) | {dps['RF-70']} ({dps['RF-70'] / len(common):.1f}) | {dps['RF-72']} ({dps['RF-72'] / len(common):.1f}) |",
            f"| unreadable decision points | {errs['RF-70']} | {errs['RF-72']} |",
            f"| unreadable first replies (of {2 * len(common)}) | {first_errs['RF-70']} | {first_errs['RF-72']} |"]
    (HERE / "rf72_talk.md").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
