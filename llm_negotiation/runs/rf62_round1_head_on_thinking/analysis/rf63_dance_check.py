"""RF-63 (issue #174), a free side check on RF-62's pavement dance: is it both people being asked at once?

The user asked for it on 2026-12-07, before RF-63's paid extraction. No model call. RF-61 (thinking off)
against RF-62 (thinking on), silent design sessions as in analysis.start_walls.

Reuses analysis.start_walls (the dance definition of RF-54/RF-62) and adds, per run:
- how decision points pair up in time (both asked within 1 s, or one asked alone);
- the time gap of each dance;
- the mirror rate: of co-asked moments where at least one person changes wall, how often both do;
- what a lone change of wall (the other not asked within 1 s) leads to.

    python llm_negotiation/runs/rf62_round1_head_on_thinking/analysis/rf63_dance_check.py
"""
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
RUNS = ("rf61_round1_head_on_full_detail", "rf62_round1_head_on_thinking")
sys.path.insert(0, str(REPO))
from analysis.start_walls import FACING, design_sessions, sessions as classify_sessions  # noqa: E402

WITHIN = 1.0


def first_wall(d):
    for step in d.get("steps") or []:
        if isinstance(step, dict) and isinstance(step.get("sidestep"), dict) and step["sidestep"].get("to") in ("left", "right"):
            return (1 if step["sidestep"]["to"] == "left" else -1) * FACING[int(d["agent_id"])]
    return None


def analyse(run: Path):
    rows = design_sessions(run)
    cls = classify_sessions(run)
    dec = defaultdict(lambda: defaultdict(list))
    with (run / "decisions.jsonl").open(encoding="utf-8") as h:
        for line in h:
            d = json.loads(line)
            if d["session_id"] in rows:
                dec[d["session_id"]][int(d["agent_id"])].append(d)
    out = Counter()
    gaps = Counter()
    dance_triggers = Counter()
    lone_change_resolved = Counter()
    per_session_dances = []
    for sid, agents in dec.items():
        resolved = cls[sid]["resolved"]
        # each agent's decisions in order, with the wall it was on before (last planned sidestep wall)
        events = {}
        for a in (0, 1):
            last = None
            ev = []
            for d in sorted(agents.get(a, []), key=lambda d: d["number"]):
                w = first_wall(d)
                changed = w is not None and last is not None and w != last
                ev.append({"t": float(d["time_s"]), "changed": changed, "trig": tuple(sorted(set(r.split(":")[0] for r in d.get("trigger_reasons") or [])))})
                if w is not None:
                    last = w
            events[a] = ev
        n_dance = 0
        for a, b in ((0, 1), (1, 0)):
            for e in events[a]:
                out["decision_points"] += 1
                partner = [f for f in events[b] if abs(f["t"] - e["t"]) < WITHIN - 1e-9]
                out["co_asked" if partner else "alone"] += 1
                if e["changed"]:
                    if partner:
                        if a == 0:
                            out["co_moments_with_change"] += 1
                            if any(f["changed"] for f in partner):
                                out["co_moments_both_change"] += 1
                                n_dance += 1
                                f = next(f for f in partner if f["changed"])
                                gaps[round(abs(f["t"] - e["t"]), 2)] += 1
                                dance_triggers[(e["trig"], f["trig"])] += 1
                        elif not any(f["changed"] for f in partner):
                            out["co_moments_with_change"] += 1  # agent 1 changed alone at a co-asked moment
                    else:
                        out["lone_changes"] += 1
                        lone_change_resolved[resolved] += 1
        per_session_dances.append((resolved, n_dance))
    fail = [n for r, n in per_session_dances if not r]
    ok = [n for r, n in per_session_dances if r]
    return {
        "sessions": len(per_session_dances),
        "failed": len(fail),
        "failed_with_dance": sum(1 for n in fail if n),
        "resolved_with_dance": sum(1 for n in ok if n),
        "dances_per_failed_session": Counter(fail),
        "decision_points": out["decision_points"],
        "co_asked_share": round(out["co_asked"] / out["decision_points"], 3),
        "co_moments_with_change": out["co_moments_with_change"],
        "co_moments_both_change (mirror)": out["co_moments_both_change"],
        "mirror_rate": round(out["co_moments_both_change"] / out["co_moments_with_change"], 3) if out["co_moments_with_change"] else None,
        "lone_changes": out["lone_changes"],
        "lone_changes_in_resolved_vs_failed": dict(lone_change_resolved),
        "dance_gap_s": dict(sorted(gaps.items())),
        "dance_triggers_top": dance_triggers.most_common(5),
    }


if __name__ == "__main__":
    lines = []
    for name in RUNS:
        lines.append(f"## {name}\n")
        for k, v in analyse(REPO / "llm_negotiation" / "runs" / name).items():
            lines.append(f"- {k}: {v}")
        lines.append("")
    text = "\n".join(lines)
    print(text)
    (Path(__file__).with_suffix(".md")).write_text("# RF-63's dance check (generated by rf63_dance_check.py)\n\n" + text, encoding="utf-8")
