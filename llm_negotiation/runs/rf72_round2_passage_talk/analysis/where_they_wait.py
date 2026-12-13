"""Where round 2's agents wait: before the narrow stretch, or inside it (issue #195, RF-72; no model call).

RF-72's report read its failures as "the one who gives way waits inside the 0.8 m stretch", without checking positions.
This script checks it from the `plan_only` replays of RF-68 to RF-72: for each person, the first moment they stand
(nearly) still before the pair has passed, and where they are then, measured along their own path from the stretch's
near end (negative: still before it). A person "waits" from the first step their speed stays below 0.3 m/s (RF-68's
plan classes) for at least 1.0 s. A person counts as inside the stretch once their centre is past its near end
(`single_file_stretches[0].entry_s_m` on their own path, from the replay's config).

Run from the repo root or anywhere: python llm_negotiation/runs/rf72_round2_passage_talk/analysis/where_they_wait.py
Writes `where_they_wait.md` beside this file.
"""
from __future__ import annotations

import collections
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
RUNS = HERE.parent.parent
STOP_MPS = 0.3
HOLD_S = 1.0
#: A waiter "stands clear" once their centre is at least this far from the centre line, which the other person walks
#: out along: two body radii (0.25 m each) and the scenario's 0.1 m safety margin.
CLEAR_M = 0.6
RUN_LIST = [
    ("RF-68", "rf68_round2_passage_from_ends", "silent"),
    ("RF-69", "rf69_round2_passage_thinking", "silent, thinking on"),
    ("RF-70", "rf70_round2_passage_standoff", "silent, stand-off re-ask"),
    ("RF-71", "rf71_round2_passage_standoff_one_at_a_time", "silent, one at a time"),
    ("RF-72", "rf72_round2_passage_talk", "talk"),
]


def resolved(folder: Path) -> dict[str, bool]:
    return {r["session_id"]: r.get("resolved_plan_only") in ("True", "true", "1")
            for r in csv.DictReader((folder / "outcomes.csv").open(encoding="utf-8")) if r["outcome"] == "completed"}


def session(replay: Path) -> dict | None:
    cfg = json.loads((replay / "config.json").read_text(encoding="utf-8"))
    entry = {a["agent_id"]: a["single_file_stretches"][0]["entry_s_m"] for a in cfg["scenario"]["agents"]}
    pairs = [json.loads(l) for l in (replay / "pair_interactions.jsonl").read_text(encoding="utf-8").splitlines() if l]
    passed = pairs[0].get("passed_time_s") if pairs else None
    rows = collections.defaultdict(list)
    for r in csv.DictReader((replay / "trajectory.csv").open(encoding="utf-8")):
        if r["speed_mps"] and r["path_s_m"] and r["y_m"]:  # empty once a person has arrived
            rows[int(r["agent_id"])].append((float(r["time_s"]), float(r["path_s_m"]), float(r["speed_mps"]),
                                             abs(float(r["y_m"]))))
    out, side = {}, {}
    for aid, traj in rows.items():
        wait = None
        for i, (t, s, v, _) in enumerate(traj):
            if passed is not None and t >= passed:
                break
            if v >= STOP_MPS:
                continue
            j = i
            while j < len(traj) and traj[j][2] < STOP_MPS:
                j += 1
            if traj[min(j, len(traj) - 1)][0] - t >= HOLD_S or j == len(traj):
                wait = (t, s - entry[aid])
                break
        out[aid] = wait
        # How far from the centre line a waiter gets once waiting (the corridor at each end is 1.75 m wide).
        side[aid] = max((y for t, _, _, y in traj if t >= wait[0]), default=0.0) if wait else None
    status = json.loads((replay / "outcome.json").read_text(encoding="utf-8"))["status"]
    return {"waits": out, "passed": passed, "side": side, "status": status}


def where(d: float) -> str:
    return "before the stretch" if d <= 0 else "inside the stretch"


def main() -> None:
    lines = ["# Where round 2's agents wait: before the narrow stretch, or inside it", "",
             "From the `plan_only` replays (`where_they_wait.py`, no model call). A person waits from the first step their "
             f"speed stays below {STOP_MPS} m/s for at least {HOLD_S} s, before the pair has passed. Distance: along their "
             "own path from the stretch's near end, negative before it. The stretch is 0.8 m wide and 4.0 m long; the two "
             "start 8.0 m apart, 1 to 3 m before their ends.", "",
             "| Run | Sessions | Someone waited | Waited before the stretch (people) | Waited inside (people) | "
             "Resolved, someone waited before | Resolved, waits only inside | Resolved, nobody waited |",
             "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    detail = []
    for label, name, cond in RUN_LIST:
        folder = RUNS / name
        res = resolved(folder)
        n = before = inside = anyone = 0
        groups = collections.Counter()
        dist = []
        for sid, ok in res.items():
            rp = folder / "replay" / sid / "plan_only"
            if not (rp / "trajectory.csv").exists():
                continue
            s = session(rp)
            n += 1
            waits = [w for w in s["waits"].values() if w]
            anyone += bool(waits)
            before += sum(where(w[1]) == "before the stretch" for w in waits)
            inside += sum(where(w[1]) == "inside the stretch" for w in waits)
            dist += [w[1] for w in waits]
            g = ("someone waited before" if any(w[1] <= 0 for w in waits) else
                 "waits only inside" if waits else "nobody waited")
            groups[(g, ok)] += 1
        cells = []
        for g in ("someone waited before", "waits only inside", "nobody waited"):
            tot = groups[(g, True)] + groups[(g, False)]
            cells.append(f"{groups[(g, True)]} / {tot}" if tot else "0 / 0")
        lines.append(f"| {label} ({cond}) | {n} | {anyone} | {before} | {inside} | " + " | ".join(cells) + " |")
        if dist:
            dist.sort()
            med = dist[len(dist) // 2]
            detail.append(f"- {label}: {len(dist)} waits; median {med:+.1f} m from the near end "
                          f"(range {dist[0]:+.1f} to {dist[-1]:+.1f} m).")
    lines += ["", "\"Resolved\" is `resolved_plan_only` over all completed sessions (4 repeats of 32 cells, not "
              "independent); each cell gives resolved / sessions in that group.", "", "Where the waits happened:", ""]
    lines += detail
    lines += ["", "## Sessions where exactly one person waited", "",
              f"Whether the one who waited stood clear of the centre line (at least {CLEAR_M} m from it at some point while "
              "waiting: two body radii and the 0.1 m safety margin), and how those sessions ended in `plan_only`.", "",
              "| Run | Waited before, stood clear: resolved | Waited before, stayed in the way: resolved | "
              "Waited inside: resolved | Stood clear, not resolved: passed with a near miss / collision / deadlock / other |",
              "| --- | --- | --- | --- | --- |"]
    for label, name, cond in RUN_LIST:
        folder = RUNS / name
        c = collections.Counter()
        fail = collections.Counter()
        for sid, ok in resolved(folder).items():
            rp = folder / "replay" / sid / "plan_only"
            if not (rp / "trajectory.csv").exists():
                continue
            s = session(rp)
            ws = {a: w for a, w in s["waits"].items() if w}
            if len(ws) != 1:
                continue
            (aid, (_, d)), = ws.items()
            g = "inside" if d > 0 else "clear" if s["side"][aid] >= CLEAR_M else "in the way"
            c[(g, ok)] += 1
            if g == "clear" and not ok:
                fail[{"completed": "near miss"}.get(s["status"], s["status"])
                     if s["status"] in ("completed", "collision", "deadlock") else "other"] += 1
        cell = lambda g: f"{c[(g, True)]} / {c[(g, True)] + c[(g, False)]}"
        lines.append(f"| {label} | {cell('clear')} | {cell('in the way')} | {cell('inside')} | "
                     f"{fail['near miss']} / {fail['collision']} / {fail['deadlock']} / {fail['other']} |")
    lines += ["", "\"Passed with a near miss\": the run completed (both reached their goals) but `plan_only` was not "
              "resolved, which in these runs means the two came within the near-miss distance (0.1 m between bodies)."]
    (HERE / "where_they_wait.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
