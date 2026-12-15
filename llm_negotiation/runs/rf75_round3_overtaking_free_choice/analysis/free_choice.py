"""RF-75 (#201): round 3 with a free choice of how to ask -- how the person behind chose to get past, whether the
person in front heard or felt it, and what came of it; beside RF-21's talk condition (#77).

No model call. Reads a run folder's outcomes.csv, decisions.jsonl and sessions/*.json and writes free_choice.md
beside this file (or into the run folder given).

Run from the repo root:
    uv run --no-project --python 3.13 --with-requirements analysis/requirements.txt \
        python llm_negotiation/runs/rf75_round3_overtaking_free_choice/analysis/free_choice.py [RUN_FOLDER]
"""
from __future__ import annotations

import collections
import json
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
RF21 = HERE.parents[1] / "rf21_round3_overtaking_screening"
SOUNDS = ("clear_throat", "cough")
TOUCHES = ("tap_shoulder",)
MOVED_M = 0.3  # RF-21's line: the person in front moved at least this far aside


def truthy(v) -> bool:
    return str(v).strip().lower() in ("true", "1", "1.0")


def category(row) -> str:
    if truthy(row["resolved_plan_only"]):
        return "resolved"
    if truthy(row["collision_plan_only"]):
        return "collision"
    if truthy(row["got_past_plan_only"]):
        return "got past, near miss" if truthy(row["near_miss_plan_only"]) else "got past, other"
    if truthy(row["deadlock_plan_only"]):
        return "never got past, stuck"
    return "never got past, time out"


def outcomes(run: Path) -> pd.DataFrame:
    df = pd.read_csv(run / "outcomes.csv")
    df["behind"] = df["behind_plan_only"].astype(int)
    df["front"] = 1 - df["behind"]
    df["category"] = df.apply(category, axis=1)
    df["front_aside_m"] = df.apply(lambda r: r[f"max_aside_m_{r['front']}_plan_only"], axis=1)
    df["front_moved"] = df["front_aside_m"].fillna(0.0) >= MOVED_M
    df["resolved"] = df["resolved_plan_only"].map(truthy)
    return df


def method(message: str, signal: str) -> str:
    """How a reply asked: words, a sound, a touch, a gesture, any mix, or nothing."""
    parts = []
    if message:
        parts.append("words")
    if signal in SOUNDS:
        parts.append(signal.replace("_", " "))
    elif signal in TOUCHES:
        parts.append("tap on the shoulder")
    elif signal not in ("none", None, ""):
        parts.append(f"gesture ({signal})")
    return " + ".join(parts) or "nothing"


def pct(k: int, n: int) -> str:
    return f"{k}/{n} ({k / n:.2f})" if n else "0/0"


def main(run: Path, out_dir: Path) -> None:
    df = outcomes(run)
    behind_of = dict(zip(df["session_id"], df["behind"]))
    decisions = [json.loads(line) for line in open(run / "decisions.jsonl", encoding="utf-8")]
    sessions = {json.loads(p.read_text(encoding="utf-8"))["session_id"]: json.loads(p.read_text(encoding="utf-8"))
                for p in sorted((run / "sessions").glob("*.json"))}

    first = {}  # session -> method of the behind person's first readable reply
    every = collections.Counter()  # every readable reply of the person behind
    ever = collections.defaultdict(set)  # session -> methods used at some point
    front_methods = collections.Counter()
    unreadable = [0, 0]
    for d in decisions:
        sid = d["session_id"]
        if sid not in behind_of:
            continue
        is_behind = d["agent_id"] == behind_of[sid]
        if d["number"] == 1:
            unreadable[0] += d["parse_error"] is not None
            unreadable[1] += 1
        if d["parse_error"] is not None:
            continue
        m = method(d.get("message") or "", d.get("signal") or "none")
        if is_behind:
            every[m] += 1
            ever[sid].update(m.split(" + "))
            first.setdefault(sid, m)
        else:
            front_methods[m] += 1

    # Whether the person in front perceived each way of asking.
    reached = collections.Counter()
    for sid, s in sessions.items():
        if sid not in behind_of:
            continue
        b = behind_of[sid]
        front = str(1 - b)
        for said in s.get("utterances") or []:
            if said["speaker_id"] == b:
                reached[("words", front in {str(k) for k in said["heard_by"]})] += 1
        for made in s.get("signals") or []:
            if made["signaller_id"] != b:
                continue
            if "heard_by" in made:
                reached[(made["signal"], front in made["heard_by"])] += 1
            elif "felt_by" in made:
                reached[(made["signal"], front in made["felt_by"])] += 1
            else:
                reached[(made["signal"], int(front) in made["seen_by"])] += 1

    df["first_method"] = df["session_id"].map(first).fillna("(no readable reply)")
    n = len(df)
    lines: list[str] = []
    w = lines.append
    w("# RF-75 (#201): round 3 with a free choice of how to ask\n")
    w(f"Run: `{run.name}`. Sessions: {n}. Outcomes from the `plan_only` replay (the agents' own plans). Resolved = the "
      "person behind got clear ahead with no collision, near miss (< 0.1 m) or deadlock. "
      f"Unreadable first replies: {pct(*unreadable)}.\n")

    w("## 1. How the person behind first asked\n")
    w("| First reply of the person behind | Sessions | Resolved |\n|---|---|---|")
    for m, group in sorted(df.groupby("first_method"), key=lambda kv: -len(kv[1])):
        w(f"| {m} | {len(group)} | {pct(int(group['resolved'].sum()), len(group))} |")
    w("")
    w("## 2. Every reply of the person behind\n")
    w("| Way of asking | Replies |\n|---|---|")
    for m, k in every.most_common():
        w(f"| {m} | {k} |")
    w("")
    used = collections.Counter(part for parts in ever.values() for part in parts)
    w("Sessions in which the person behind used each way at least once: "
      + ", ".join(f"{k} {v}" for k, v in used.most_common()) + ".\n")

    w("## 3. Did the person in front perceive it?\n")
    w("| Way | Perceived | Not perceived |\n|---|---|---|")
    for kind in sorted({k for k, _ in reached}):
        w(f"| {kind} | {reached[(kind, True)]} | {reached[(kind, False)]} |")
    w("")

    w("## 4. Outcomes\n")
    w("| Outcome | Sessions |\n|---|---|")
    for cat, k in df["category"].value_counts().items():
        w(f"| {cat} | {k} |")
    w("")
    w("| Headphones on the person in front | Resolved | Person in front moved >= 0.3 m |\n|---|---|---|")
    for hp, group in df.groupby("headphones"):
        w(f"| {hp} | {pct(int(group['resolved'].sum()), len(group))} | {pct(int(group['front_moved'].sum()), len(group))} |")
    w("")
    moved, still = df[df["front_moved"]], df[~df["front_moved"]]
    w(f"Resolved when the person in front moved at least {MOVED_M} m aside: {pct(int(moved['resolved'].sum()), len(moved))}; "
      f"when not: {pct(int(still['resolved'].sum()), len(still))}.\n")
    w("Replies of the person in front, by way: " + ", ".join(f"{k} {v}" for k, v in front_methods.most_common()) + ".\n")

    if (RF21 / "outcomes.csv").exists() and run.resolve() != RF21.resolve():
        base = outcomes(RF21)
        base = base[base["condition"] == "talk"]
        w("## 5. Beside RF-21's talk condition (words and gestures only, both asked together)\n")
        w("| | RF-21 talk | RF-75 free choice |\n|---|---|---|")
        for label, sel in (("all", lambda d: d), ("no headphones", lambda d: d[d["headphones"] == "neither"]),
                           ("headphones", lambda d: d[d["headphones"] == "ahead"])):
            a, b = sel(base), sel(df)
            w(f"| resolved, {label} | {pct(int(a['resolved'].sum()), len(a))} | {pct(int(b['resolved'].sum()), len(b))} |")
        w(f"| person in front moved >= 0.3 m | {pct(int(base['front_moved'].sum()), len(base))} | "
          f"{pct(int(df['front_moved'].sum()), len(df))} |")
        w("")
        w("Two things changed at once, so the difference is not the free choice alone: RF-75 also asks one person first "
          "(the user's standing decision of 2026-12-15), and repeats each cell 8 times where RF-21 did 4.\n")

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "free_choice.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    run = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent
    main(run, HERE if run.resolve() == HERE.parent.resolve() else run / "analysis")
