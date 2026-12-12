"""Issue #189 (RF-69): the passage met from its ends with thinking mode on, against RF-68's run with it off.

The two runs hold the same 128 sessions (RF-68's config but for the `llm` block and the cap; `test_rf69_resume_cap.py`
checks it). `python -m analysis.compare` gives the gate's 32 design sessions; this script adds what that leaves out:

1. the `plan_only` outcome of all 128 sessions in each run, and the paired table over all 128;
2. who passed first in the resolved sessions, by layout (person 1, west, is nearer the stretch in the 1 m / 3 m layout);
3. what the thinking-on agents' first reasoning (`reasoning_content` of the first decision point's last attempt) says:
   whether they consider that the other may stop or wait as well, think about turns or who goes first, or plan to let the other go
   first or to go first themselves (keyword patterns below, case ignored; a count of mentions, not a coding);
4. how the sessions where both first plans moved aside and waited went on: the later plans and how they ended;
5. replies cut off at the reply cap (`finish_reason: length`).

No model call. From the repository root:

    python llm_negotiation/runs/rf69_round2_passage_thinking/analysis/rf69_vs_rf68.py

writes `rf69_vs_rf68.md` beside this file.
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
RF68 = RUN.parent / "rf68_round2_passage_from_ends"
STOP_MPS = 0.3  # as `rf69_first_plans.py` and RF-68's script

PATTERNS = {
    # Checked by hand on a sample of 10 matches (2026-12-12): most consider that the other may stop or wait, or a
    # deadlock, and weigh it; a few say the other might stop *for them*. A looser first pattern (anything within 40
    # characters) caught "she will reach us" and "Wait, his left", and was dropped.
    "considers that the other may stop or wait too, or a deadlock": (
        r"\b(they|she|he|the other( person)?) (might|may|could|will|would|also|too)( also)? (wait|stop|yield|hold back|give way)\b",
        r"\bboth (of us )?(wait|stop|yield|give way)", r"dead ?lock", r"stand-?off", r"after you", r"both waiting"),
    "turns, or who goes first": (r"take turns?", r"\bturns\b", r"who goes first", r"who should go first", r"one at a time"),
    "lets the other go first": (
        r"let (her|him|them|the other( person)?) (go|pass|through)( first)?", r"(she|he|they) (can|should|could) go first",
        r"wait for (her|him|them|the other( person)?) to (pass|go|come|get) through", r"give way", r"\byield"),
    "goes first itself": (r"\b(i|we) (will|'ll|should|can|could) (go|pass)( through)? first", r"\b(i|we) (go|pass) first",
                          r"\b(i|we)'ll (go|pass)( through)? first", r"\bme first", r"\bus first"),
}


def true(row: dict, col: str) -> bool:
    return row.get(col) in ("True", "true", "1")


def outcome(row: dict) -> str:
    if true(row, "resolved_plan_only"):
        return "resolved"
    if true(row, "collision_plan_only"):
        return "collision"
    if true(row, "deadlock_plan_only"):
        return "deadlock"
    if true(row, "near_miss_plan_only"):
        return "near miss"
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


def binom_two_sided(k: int, n: int) -> float:
    pk = math.comb(n, k) / 2 ** n
    return min(1.0, sum(math.comb(n, i) / 2 ** n for i in range(n + 1) if math.comb(n, i) / 2 ** n <= pk * (1 + 1e-9)))


def mcnemar(b: int, c: int) -> float:
    return binom_two_sided(min(b, c), b + c) if b + c else 1.0


def main() -> None:
    runs = {}
    for name, folder in (("RF-68 (thinking off)", RF68), ("RF-69 (thinking on)", RUN)):
        runs[name] = {r["session_id"]: r for r in csv.DictReader((folder / "outcomes.csv").open(encoding="utf-8"))
                      if r["outcome"] == "completed"}
    off, on = runs.values()
    common = sorted(set(off) & set(on))
    out = ["# RF-69 against RF-68: the passage from its ends, thinking mode on and off", "",
           f"From both runs' `outcomes.csv` and RF-69's sessions, by `rf69_vs_rf68.py` (no model call). Sessions completed in "
           f"both: {len(common)}. The gate's 32 design sessions are in `compare_rf68_round2_passage_from_ends_silent.md`; this covers all 128.", "",
           "## 1. `plan_only` outcome, all sessions", "", "| Outcome | " + " | ".join(runs) + " |", "| --- | --- | --- |"]
    counts = {n: collections.Counter(outcome(r[s]) for s in common) for n, r in runs.items()}
    for o in ("resolved", "collision", "deadlock", "near miss", "other"):
        if any(c[o] for c in counts.values()):
            out.append(f"| {o} | " + " | ".join(f"{counts[n][o]}" for n in runs) + " |")
    both = sum(outcome(off[s]) == "resolved" and outcome(on[s]) == "resolved" for s in common)
    only_off = sum(outcome(off[s]) == "resolved" and outcome(on[s]) != "resolved" for s in common)
    only_on = sum(outcome(off[s]) != "resolved" and outcome(on[s]) == "resolved" for s in common)
    neither = len(common) - both - only_off - only_on
    out += ["", "Paired over all sessions (resolved in `plan_only`):", "",
            "| | resolved, thinking on | not resolved, thinking on |", "| --- | --- | --- |",
            f"| resolved, thinking off | {both} | {only_off} |", f"| not resolved, thinking off | {only_on} | {neither} |", "",
            f"McNemar's exact test (two-sided) on the {only_off + only_on} sessions that changed: p = {mcnemar(only_off, only_on):.3g}. "
            "The 128 sessions are 4 repeats of 32 cells, so they are not independent; the design-only test is in `compare_rf68_round2_passage_from_ends_silent.md`."]

    out += ["", "## 2. Who passed first, in the resolved sessions", "",
            "Person 1 is the west walker; in the 1 m / 3 m layout person 1 starts 1 m from the stretch, person 2 3 m.", "",
            "| Run | Layout | Resolved | Person 1 first | Person 2 first | Binomial p (even split) |", "| --- | --- | --- | --- | --- | --- |"]
    for n, rows in runs.items():
        for geo in sorted({rows[s]["geometry"] for s in common}):
            res = [rows[s] for s in common if rows[s]["geometry"] == geo and outcome(rows[s]) == "resolved"]
            p1 = sum(r["who_passed_first_plan_only"] == "0" for r in res)
            p2 = sum(r["who_passed_first_plan_only"] == "1" for r in res)
            p = binom_two_sided(min(p1, p2), p1 + p2) if p1 + p2 else float("nan")
            out.append(f"| {n} | {geo} | {len(res)} | {p1} | {p2} | {p:.3g} |")

    first_reasoning: dict[tuple[str, int], str] = {}
    later: dict[tuple[str, int], list[str]] = collections.defaultdict(list)
    first_kind: dict[tuple[str, int], str] = {}
    lengths = collections.Counter()
    for f in sorted((RUN / "sessions").glob("*.json")):
        s = json.loads(f.read_text(encoding="utf-8"))
        if s["session_id"] not in on:
            continue
        for dp in s.get("decision_points") or []:
            for a in dp.get("attempts") or []:
                lengths[a.get("finish_reason")] += 1
        for db in s.get("debriefs") or []:
            for a in db.get("attempts") or []:
                lengths[a.get("finish_reason")] += 1
        seen: set[int] = set()
        for dp in s.get("decision_points") or []:
            agent = int(dp.get("agent_id", dp.get("agent", -1)))
            key = (s["session_id"], agent)
            steps = (dp.get("parsed") or {}).get("steps") if dp.get("parsed") else None
            if agent not in seen:
                seen.add(agent)
                attempts = dp.get("attempts") or []
                first_reasoning[key] = (attempts[-1].get("reasoning_content") or "") if attempts else ""
                first_kind[key] = kind(steps)
            else:
                later[key].append(kind(steps))

    out += ["", "## 3. What the first reasoning says (thinking on)", "",
            f"Over the {len(first_reasoning)} agents' first decision point. A row counts an agent whose reasoning matches any "
            "of its patterns (in the script); an agent can be in several rows. Keywords, not a coding: a match can be a "
            "thought the agent then rejects.", "",
            "| Mentions | Agents | Share | Their first plan moves aside and waits |", "| --- | --- | --- | --- |"]
    hits: dict[str, set] = {}
    for label, pats in PATTERNS.items():
        rx = [re.compile(p, re.IGNORECASE) for p in pats]
        hits[label] = {k for k, t in first_reasoning.items() if any(r.search(t) for r in rx)}
        h = hits[label]
        out.append(f"| {label} | {len(h)} | {len(h) / len(first_reasoning):.2f} | "
                   f"{sum(first_kind.get(k) == 'moves aside and waits' for k in h)} |")
    lens = sorted(len(t) for t in first_reasoning.values())
    out += ["", f"First reasoning length: median {lens[len(lens) // 2]:,} characters (range {lens[0]:,} to {lens[-1]:,})."]

    both_wait = [s for s in common if all(first_kind.get((s, a)) == "moves aside and waits" for a in (0, 1))]
    out += ["", "## 4. When both first plans moved aside and waited", "",
            f"Sessions: **{len(both_wait)}** of {len(common)}. Their `plan_only` outcome, and whether either agent considered that the "
            "other may stop or wait too (section 3's first row) in its first reasoning:", "",
            "| Outcome | Sessions | Either considered the other may stop or wait too |", "| --- | --- | --- |"]
    exp = hits["considers that the other may stop or wait too, or a deadlock"]
    by = collections.defaultdict(list)
    for s in both_wait:
        by[outcome(on[s])].append(s)
    for o, ss in sorted(by.items(), key=lambda kv: -len(kv[1])):
        out.append(f"| {o} | {len(ss)} | {sum(any((s, a) in exp for a in (0, 1)) for s in ss)} |")
    out += ["", "Their later plans (every decision point after the first, both agents), by the session's outcome:", "",
            "| Outcome | Later plans | Moves aside and waits | Stopped, not aside | Moves aside, keeps moving | Walks on | Backs up | Unreadable |",
            "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for o, ss in sorted(by.items(), key=lambda kv: -len(kv[1])):
        c = collections.Counter(k for s in ss for a in (0, 1) for k in later.get((s, a), []))
        out.append(f"| {o} | {sum(c.values())} | {c['moves aside and waits']} | {c['stopped without moving aside']} | "
                   f"{c['moves aside, keeps moving']} | {c['walks on']} | {c['backs up']} | {c['unreadable']} |")

    out += ["", "## 5. Replies cut off at the reply cap", "",
            f"`finish_reason` over every attempt of the completed sessions (decisions and debriefs): "
            + ", ".join(f"{k}: {v}" for k, v in sorted(lengths.items(), key=lambda kv: str(kv[0]))) + ". "
            "A reply cut off by `length` (16,000 tokens, reasoning included) is retried or refused like any unreadable reply."]
    (HERE / "rf69_vs_rf68.md").write_text("\n".join(out) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
