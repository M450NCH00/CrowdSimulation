"""Did round 2's agents back out of the narrow stretch to let the other through? (RF-15, issue #70; no model call).

Asked by the user on 2026-12-14: "was there any cases where the agent decide to back up until the other person can walk
through before going through the passage himself?" This script answers from the logs of RF-19 and RF-68 to RF-72, and,
for comparison, RF-49's corridor menu (which offered a fixed "step back"):

1. Plans: replies with a step that walks backwards (`back_up_m`), in all decisions and in first plans.
2. Movement: in each `plan_only` replay, the furthest a person walked back along the corridor (x, signed by their own
   direction of travel) from the furthest point they had reached. "Walked back" means at least 0.2 m. The outcome
   column `backed_up_*` is not used: it counts any velocity against the path's heading, so a diagonal sidestep counts
   as backing up (RF-69: 69 sessions by that column, 67 by movement).
3. RF-69 (thinking on), where exactly one person walked back: where they started and ended relative to the stretch,
   whether they then stood clear (at least 0.6 m off the centre line: two body radii and the 0.1 m margin, as in
   `where_they_wait.py`) and whether the other person then came through the stretch.
4. RF-69's plans that back up: at which decision point, and what step follows the back-up.
5. RF-69's reasoning (thinking on): how many reasonings mention backing up, and how many of those turn it down as
   not needed. A regular-expression count, not a reading; quotes are examples.

Run from anywhere: python llm_negotiation/runs/rf72_round2_passage_talk/analysis/backing_up.py
Writes `backing_up.md` beside this file.
"""
from __future__ import annotations

import collections
import csv
import json
import re
import statistics as st
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = HERE.parent.parent
MIN_BACK_M = 0.2
CLEAR_M = 0.6
RUN_LIST = [
    ("RF-19", "rf19_round2_passage_screening", "face to face inside the stretch, silent"),
    ("RF-68", "rf68_round2_passage_from_ends", "met from its ends, silent"),
    ("RF-69", "rf69_round2_passage_thinking", "silent, thinking on"),
    ("RF-70", "rf70_round2_passage_standoff", "silent, stand-off re-ask"),
    ("RF-71", "rf71_round2_passage_standoff_one_at_a_time", "silent, one at a time"),
    ("RF-72", "rf72_round2_passage_talk", "talk"),
]
MENU_RUNS = ["rf49_round1_head_on_menu", "rf49_round1_head_on_menu_abs", "rf49_round1_head_on_menu_abs_swap"]
BACK_WORDS = re.compile(r"back(ing)? (up|out|away|off)|walk(ing)? backwards?|step(ping)? back|retreat|revers", re.I)
NOT_NEEDED = re.compile(r"no need|not needed|unnecessary|don'?t need|not necessary|needn'?t", re.I)


def ends(o: dict) -> str:
    for key in ("resolved", "collision", "deadlock", "near_miss"):
        if o.get(f"{key}_plan_only"):
            return key
    return "other"


def backs_up(d: dict) -> bool:
    return any(s.get("back_up_m") for s in (d.get("steps") or []))


def plans(folder: Path) -> dict:
    rows = [json.loads(l) for l in (folder / "decisions.jsonl").open(encoding="utf-8") if l.strip()]
    ok = [d for d in rows if not d.get("parse_error")]
    first = [d for d in ok if d["number"] == 1]
    back = [d for d in ok if backs_up(d)]
    return {"readable": len(ok), "first": len(first), "back": len(back), "back_first": sum(backs_up(d) for d in first),
            "back_sessions": len({d["session_id"] for d in back}), "rows": ok}


def replay(path: Path) -> dict:
    cfg = json.loads((path / "config.json").read_text(encoding="utf-8"))
    agents = {a["agent_id"]: a for a in cfg["scenario"]["agents"]}
    sign = {k: (1 if a["start"]["x"] < a["goal"]["x"] else -1) for k, a in agents.items()}
    entry = {k: sign[k] * a["start"]["x"] + a["single_file_stretches"][0]["entry_s_m"] for k, a in agents.items()}
    track = collections.defaultdict(list)  # (time, metres past own entry of the stretch, metres off the centre line)
    for r in csv.DictReader((path / "trajectory.csv").open(encoding="utf-8")):
        if r["x_m"] and r["y_m"]:
            k = int(r["agent_id"])
            track[k].append((float(r["time_s"]), sign[k] * float(r["x_m"]) - entry[k], abs(float(r["y_m"]))))
    backs = {}
    for k, t in track.items():
        peak, at_peak, best = -1e9, None, None
        for time_s, s, _ in t:
            if s > peak:
                peak, at_peak = s, time_s
            if peak - s >= MIN_BACK_M and (best is None or peak - s > best["metres"]):
                best = {"metres": peak - s, "t": at_peak, "from_m": peak, "to_m": s}
        if best:
            backs[k] = best
    return {"track": track, "backs": backs}


def movement(folder: Path) -> list[dict]:
    out = []
    for line in (folder / "outcomes.jsonl").open(encoding="utf-8"):
        o = json.loads(line)
        if o.get("outcome") != "completed":
            continue
        path = folder / "replay" / o["session_id"] / "plan_only"
        if not path.exists():
            continue
        r = replay(path)
        out.append({"sid": o["session_id"], "end": ends(o), **r,
                    "column": bool(o.get("backed_up_a_plan_only") or o.get("backed_up_b_plan_only"))})
    return out


def one_backer(rows: list[dict]) -> list[dict]:
    out = []
    for r in rows:
        if len(r["backs"]) != 1:
            continue
        (k, b), = r["backs"].items()
        other = 1 - k
        after = [p for p in r["track"][k] if p[0] >= b["t"]]
        other_at = [p[1] for p in r["track"][other] if p[0] <= b["t"]]
        out.append({"sid": r["sid"], "end": r["end"], **b,
                    "stood_clear": max((p[2] for p in after), default=0.0) >= CLEAR_M,
                    "other_came": any(p[1] > 0 for p in r["track"][other] if p[0] >= b["t"]),
                    "other_inside_then": bool(other_at) and other_at[-1] > 0})
    return out


def reasoning(folder: Path) -> dict:
    total = mention = turned_down = 0
    first_total = first_mention = 0
    examples = []

    def walk(o):
        if isinstance(o, dict):
            if isinstance(o.get("reasoning_content"), str):
                yield o
            for v in o.values():
                yield from walk(v)
        elif isinstance(o, list):
            for v in o:
                yield from walk(v)

    for f in sorted((folder / "sessions").glob("*.json")):
        for o in walk(json.loads(f.read_text(encoding="utf-8"))):
            text = o["reasoning_content"]
            total += 1
            m = BACK_WORDS.search(text)
            if not m:
                continue
            mention += 1
            window = text[m.start(): m.end() + 120]
            if NOT_NEEDED.search(window):
                turned_down += 1
                if len(examples) < 4:
                    examples.append(" ".join(text[max(0, m.start() - 160): m.end() + 120].split()))
    return {"total": total, "mention": mention, "turned_down": turned_down, "examples": examples}


def pct(a: int, b: int) -> str:
    return f"{a} of {b}" + (f" ({a / b:.2f})" if b else "")


def main() -> None:
    L = ["# Did round 2's agents back out of the narrow stretch?", "",
         "From `backing_up.py` (no model call): RF-19 and RF-68 to RF-72's decision logs and `plan_only` replays, RF-69's "
         "reasoning (thinking on), and RF-49's corridor menu for comparison. A person *walked back* if they moved at least "
         f"{MIN_BACK_M} m back along the corridor from the furthest point they had reached. The stretch is 0.8 m wide and "
         "4.0 m long between corridors 1.75 m wide; bodies 0.5 m wide (0.7 m with a suitcase).", "",
         "## 1. How often", "",
         "| Run | Set-up | Plans that walk back (first plans) | Sessions with such a plan | Sessions where someone walked back | Of those, resolved | Nobody walked back: resolved |",
         "| --- | --- | --- | --- | --- | --- | --- |"]
    moved = {}
    for name, run, what in RUN_LIST:
        folder = RUNS / run
        p = plans(folder)
        m = movement(folder)
        moved[name] = m
        b = [r for r in m if r["backs"]]
        n = [r for r in m if not r["backs"]]
        L.append(f"| {name} | {what} | {p['back']} of {p['readable']} ({p['back_first']} of {p['first']}) | "
                 f"{p['back_sessions']} of {len(m)} | {len(b)} | {pct(sum(r['end'] == 'resolved' for r in b), len(b))} | "
                 f"{pct(sum(r['end'] == 'resolved' for r in n), len(n))} |")
    L += ["", "No first plan in any run walks back. RF-19 is the layout where backing out is the only way through (both "
          "start inside the stretch, face to face), and no plan there walks back at all.", "",
          "The outcome column `backed_up_*` overstates: it counts any movement against the path's heading, so a diagonal "
          "sidestep counts. By that column: " + ", ".join(f"{k} {sum(r['column'] for r in v)}" for k, v in moved.items())
          + " sessions.", ""]

    r69 = moved["RF-69"]
    groups = {"one": [r for r in r69 if len(r["backs"]) == 1], "both": [r for r in r69 if len(r["backs"]) == 2],
              "nobody": [r for r in r69 if not r["backs"]]}
    L += ["## 2. RF-69 (thinking on): how the sessions ended", "",
          "| Who walked back | Sessions | Resolved | Collision | Deadlock | Near miss |", "| --- | --- | --- | --- | --- | --- |"]
    for g, rs in groups.items():
        c = collections.Counter(r["end"] for r in rs)
        L.append(f"| {g} | {len(rs)} | {c['resolved']} | {c['collision']} | {c['deadlock']} | {c['near_miss']} |")

    ob = one_backer(r69)
    L += ["", "## 3. RF-69, one person walked back: what happened next", "",
          f"- Sessions: {len(ob)}. Where the backer started walking back (metres past their own end of the stretch; "
          f"positive is inside): median {st.median(x['from_m'] for x in ob):.2f}; inside the stretch in "
          f"{sum(x['from_m'] > 0 for x in ob)}.",
          f"- Walked back: median {st.median(x['metres'] for x in ob):.2f} m (from {min(x['metres'] for x in ob):.2f} to "
          f"{max(x['metres'] for x in ob):.2f}); ended a median {-st.median(x['to_m'] for x in ob):.2f} m before the stretch.",
          f"- The other person was inside the stretch at that moment in {sum(x['other_inside_then'] for x in ob)}.",
          f"- Afterwards the backer stood clear (at least {CLEAR_M} m off the centre line) in "
          f"{sum(x['stood_clear'] for x in ob)}; the other person came into the stretch in {sum(x['other_came'] for x in ob)}.",
          "", "| Backer afterwards | Other person | Sessions | Resolved | Collision | Deadlock | Near miss |",
          "| --- | --- | --- | --- | --- | --- | --- |"]
    for clear in (True, False):
        for came in (True, False):
            rs = [x for x in ob if x["stood_clear"] == clear and x["other_came"] == came]
            if not rs:
                continue
            c = collections.Counter(x["end"] for x in rs)
            L.append(f"| {'stood clear' if clear else 'stayed on the centre line'} | "
                     f"{'came through' if came else 'never entered'} | {len(rs)} | {c['resolved']} | {c['collision']} | "
                     f"{c['deadlock']} | {c['near_miss']} |")

    p69 = plans(RUNS / "rf69_round2_passage_thinking")
    back_rows = [d for d in p69["rows"] if backs_up(d)]
    by_point = collections.Counter(d["number"] for d in back_rows)
    nxt = collections.Counter()
    for d in back_rows:
        steps = d["steps"]
        i = next(j for j, s in enumerate(steps) if s.get("back_up_m"))
        s = steps[i + 1] if i + 1 < len(steps) else None
        if s is None:
            nxt["nothing after it"] += 1
        elif s.get("sidestep"):
            nxt["a sidestep"] += 1
        elif s.get("speed_mps") == 0 and s.get("until") == "other_passes":
            nxt["stand still until the other passes"] += 1
        else:
            nxt["another step"] += 1
    amounts = [s["back_up_m"] for d in back_rows for s in d["steps"] if s.get("back_up_m")]
    aside = [d["steps"][i + 1]["sidestep"]["metres"] for d in back_rows for i, s in enumerate(d["steps"])
             if s.get("back_up_m") and i + 1 < len(d["steps"]) and d["steps"][i + 1].get("sidestep")]
    L += ["", "## 4. RF-69's plans that walk back", "",
          f"- {len(back_rows)} plans in {len({d['session_id'] for d in back_rows})} sessions. By decision point (1 is the "
          "first plan; up to 6): " + ", ".join(f"{k}: {by_point[k]}" for k in sorted(by_point)) + ".",
          f"- Distance asked for: median {st.median(amounts):.2f} m (from {min(amounts):.2f} to {max(amounts):.2f}).",
          "- The step after the back-up: " + ", ".join(f"{k} {v}" for k, v in nxt.most_common()) + ".",
          f"- Where a sidestep follows ({len(aside)} plans), it asks for a median {st.median(aside):.2f} m (from "
          f"{min(aside):.2f} to {max(aside):.2f}); {sum(v >= CLEAR_M for v in aside)} ask for at least {CLEAR_M} m. "
          "A back-up and a sidestep cannot share one step (the reply format refuses it), so it takes two.", ""]

    rs = reasoning(RUNS / "rf69_round2_passage_thinking")
    L += ["## 5. RF-69's reasoning (thinking on)", "",
          f"- {rs['mention']} of {rs['total']} reasonings mention backing up or walking backwards (a word count: some "
          "describe the other person, not their own option).",
          f"- {rs['turned_down']} of those say, within the next few words, that it is not needed. Examples:", ""]
    L += [f"  > …{e}…" for e in rs["examples"]]

    menu = [plans(RUNS / r) for r in MENU_RUNS if (RUNS / r / "decisions.jsonl").exists()]
    L += ["", "## 6. For comparison: RF-49's corridor menu", "",
          f"RF-49 (round 1's head-on corridor, issue #138) offered a fixed \"step back\" (0.5 m at the backing speed, "
          f"0.92 m/s) beside the sidesteps. It was chosen in {sum(m['back'] for m in menu)} of "
          f"{sum(m['readable'] for m in menu)} readable decisions. In a corridor two people can pass, so it was never needed.",
          ""]
    (HERE / "backing_up.md").write_text("\n".join(L), encoding="utf-8", newline="\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
