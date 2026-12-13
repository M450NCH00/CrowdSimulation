"""RF-21 (#77): round 3, someone behind says "excuse me" -- what happened, and why sessions failed.

No model call. Reads the run's outcomes.csv and decisions.jsonl and writes rf21_overtaking.md beside this file.

Run from the repo root:
    uv run --no-project --python 3.13 --with-requirements analysis/requirements.txt \
        python llm_negotiation/runs/rf21_round3_overtaking_screening/analysis/rf21_overtaking.py
"""
from __future__ import annotations

import collections
import json
import re
from pathlib import Path

import pandas as pd
from scipy.stats import fisher_exact

HERE = Path(__file__).resolve().parent
RUN = HERE.parent
DESIGN_REPEAT = 1  # the gate's sessions: repeat 1 of every cell


def truthy(v) -> bool:
    return str(v).strip().lower() in ("true", "1", "1.0")


def category(row) -> str:
    if truthy(row["resolved_plan_only"]):
        return "resolved"
    if truthy(row["collision_plan_only"]):
        return "collision"
    if truthy(row["got_past_plan_only"]):
        return "got past, near miss" if truthy(row["near_miss_plan_only"]) else "got past, other (deadlock flag)"
    if truthy(row["deadlock_plan_only"]):
        return "never got past, stuck"
    return "never got past, time out"


def load():
    df = pd.read_csv(RUN / "outcomes.csv")
    df["behind"] = df["behind_plan_only"].astype(int)
    df["front"] = 1 - df["behind"]
    df["category"] = df.apply(category, axis=1)
    df["front_aside_m"] = df.apply(lambda r: r[f"max_aside_m_{r['front']}_plan_only"], axis=1)
    df["front_side"] = df.apply(lambda r: r[f"aside_side_{r['front']}_plan_only"], axis=1)
    df["behind_aside_m"] = df.apply(lambda r: r[f"max_aside_m_{r['behind']}_plan_only"], axis=1)
    df["behind_side"] = df.apply(lambda r: r[f"aside_side_{r['behind']}_plan_only"], axis=1)
    decisions = [json.loads(l) for l in open(RUN / "decisions.jsonl", encoding="utf-8")]
    return df, decisions


def table(counts: dict, total_label="sessions") -> str:
    return "\n".join(f"| {k} | {v} |" for k, v in counts.items())


def unreadable_kind(err: str) -> str:
    if "other_passes" in err and ("unknown_start" in err or "'until': 'other_passes'" in err):
        return "a step starting (or nested) at 'the other passes'"
    if "with_nobody_in_view" in err:
        return "a distance to someone not in view (heard only)"
    if "after_seconds" in err:
        return "a time ('after N seconds') the format does not offer"
    if "beyond_current" in err:
        return "a distance farther than the other already is"
    return "other: " + err.split(":")[0]


def main() -> None:
    df, decisions = load()
    out = []
    w = out.append
    n = len(df)
    design = df[df["repeat"] == DESIGN_REPEAT]
    w("# RF-21 (#77): round 3, someone behind says \"excuse me\"\n")
    w(f"Sessions: {n} (design, repeat 1: {len(design)}). Outcomes from the `plan_only` replay (the agents' own plans, "
      "ORCA not steering them apart). Resolved = the person behind got clear ahead (by the two radii) with no collision, "
      "near miss (< 0.1 m) or deadlock.\n")

    # 1. outcome categories
    w("## 1. How each session ended (plan_only)\n")
    for label, sub in (("all 192", df), ("design (gate's 48)", design)):
        c = sub["category"].value_counts()
        w(f"**{label}**\n\n| Ending | Sessions |\n| --- | --- |")
        w(table(c.to_dict()))
        w("")
    w("**By condition (all 192)**\n")
    ct = pd.crosstab(df["condition"], df["category"])
    w(ct.to_markdown() + "\n")
    w("**Baselines (all 192):** " + ", ".join(
        f"{m}: resolved {int(df[f'resolved_{m}'].map(truthy).sum())}, got past {int(df[f'got_past_{m}'].map(truthy).sum())}"
        for m in ("plan_only", "plan_orca", "plain_orca")) + ".\n")
    gp = df[df["category"] == "got past, near miss"]["min_separation_m_plan_only"]
    if len(gp):
        w(f"Got past with a near miss: closest gap median {gp.median():.2f} m (range {gp.min():.2f} to {gp.max():.2f}).\n")

    # 2. moving over
    w("## 2. How far each moved over (plan_only, largest distance from the centre line)\n")
    w("The corridor is 1.4 m wide and bodies 0.5 m: each must be at least 0.35 m off the centre line, on opposite "
      "sides, for 0.3 m of room; the person in front alone would need about 0.45 m with the other on the line.\n")
    rows = []
    for cat, sub in df.groupby("category"):
        rows.append((cat, len(sub), sub["front_aside_m"].median(), (sub["front_aside_m"] >= 0.3).sum(),
                     sub["behind_aside_m"].median(),
                     ((sub["front_side"].notna()) & (sub["behind_side"].notna()) & (sub["front_side"] != sub["behind_side"])).sum()))
    w("| Ending | n | front: median aside (m) | front >= 0.3 m | behind: median aside (m) | opposite sides |")
    w("| --- | --- | --- | --- | --- | --- |")
    for r in rows:
        w(f"| {r[0]} | {r[1]} | {r[2]:.2f} | {r[3]} | {r[4]:.2f} | {r[5]} |")
    w("")
    w("**Side the person in front moved to (all 192):** " + ", ".join(
        f"{k}: {v}" for k, v in df["front_side"].fillna("did not move (< 0.05 m)").value_counts().items()) + ".\n")
    w("**Side the person behind moved to (all 192):** " + ", ".join(
        f"{k}: {v}" for k, v in df["behind_side"].fillna("did not move (< 0.05 m)").value_counts().items()) + ".\n")
    # resolved vs front moved enough
    moved = df["front_aside_m"] >= 0.3
    w(f"Front moved at least 0.3 m: {int(moved.sum())} sessions, {int(df[moved]['category'].eq('resolved').sum())} resolved; "
      f"less: {int((~moved).sum())}, {int(df[~moved]['category'].eq('resolved').sum())} resolved.\n")

    # 3. when the person in front was first asked
    w("## 3. When the person in front was first asked\n")
    by_session = collections.defaultdict(list)
    for d in decisions:
        by_session[d["session_id"]].append(d)
    first = {}
    for _, r in df.iterrows():
        ds = sorted((d for d in by_session[r["session_id"]] if d["agent_id"] == r["front"]), key=lambda d: d["time_s"])
        first[r["session_id"]] = ds[0] if ds else None
    df["front_asked"] = df["session_id"].map(lambda s: first[s] is not None)
    df["front_first_s"] = df["session_id"].map(lambda s: first[s]["time_s"] if first[s] else None)

    def why(s):
        d = first[s]
        if d is None:
            return "never asked"
        reasons = d.get("trigger_reasons") or []
        if any(str(x).startswith("hears") or "heard" in str(x) for x in reasons):
            return "heard"
        if any(str(x).startswith("perceives") for x in reasons):
            return "perceives"
        return ",".join(map(str, reasons)) or "?"
    df["front_first_reason"] = df["session_id"].map(why)
    ct = pd.crosstab([df["condition"], df["headphones"]], df["front_asked"]).rename(columns={True: "asked", False: "never asked"})
    w(ct.to_markdown() + "\n")
    w("**First prompt reasons (all 192):** " + ", ".join(f"{k}: {v}" for k, v in df["front_first_reason"].value_counts().items()) + ".\n")
    med = df.groupby(["condition", "headphones"])["front_first_s"].median().round(1)
    w("**Median time of the front's first prompt (s), by condition and headphones:**\n\n" + med.to_frame("median s").to_markdown() + "\n")
    w("**Resolved by whether the front was ever asked:** " + ", ".join(
        f"{'asked' if k else 'never asked'}: {int(v.sum())} of {len(v)}" for k, v in df.groupby("front_asked")["category"].apply(lambda s: s.eq('resolved'))
        .groupby(level=0)) + ".\n")

    # first plans of the front
    def front_plan(s):
        d = first[s]
        if d is None:
            return "never asked"
        if d.get("parse_error"):
            return "unreadable"
        side = (d.get("coded") or {}).get("side")
        return f"moves {side}" if side in ("left", "right") else "no sidestep"
    df["front_plan"] = df["session_id"].map(front_plan)
    w("**The front's first plan (all 192):** " + ", ".join(f"{k}: {v}" for k, v in df["front_plan"].value_counts().items()) + ".\n")
    ct = pd.crosstab(df["front_plan"], df["category"].eq("resolved")).rename(columns={True: "resolved", False: "not"})
    w(ct.to_markdown() + "\n")

    # 4. headphones
    w("## 4. Headphones on the person in front\n")
    for label, sub in (("all 192", df), ("design (48)", design)):
        t = pd.crosstab(sub["headphones"], sub["category"].eq("resolved"))
        a = [[int(t.loc[h].get(True, 0)), int(t.loc[h].get(False, 0))] for h in ("neither", "ahead")]
        _, p = fisher_exact(a)
        w(f"- {label}: no headphones {a[0][0]} of {sum(a[0])} resolved; headphones {a[1][0]} of {sum(a[1])} (Fisher p {p:.2f}).")
    w("")
    ct = pd.crosstab([df["condition"], df["headphones"]], df["category"].eq("resolved")).rename(columns={True: "resolved", False: "not"})
    w(ct.to_markdown() + "\n")

    # 5. unreadable replies
    w("## 5. Unreadable replies\n")
    firsts = {}
    for d in decisions:
        k = (d["session_id"], d["agent_id"])
        if k not in firsts or d["time_s"] < firsts[k]["time_s"]:
            firsts[k] = d
    fu = [d for d in firsts.values() if d.get("parse_error")]
    allu = [d for d in decisions if d.get("parse_error")]
    w(f"First replies: {len(fu)} of {len(firsts)} unreadable ({len(fu)/len(firsts):.3f}); all decision points: "
      f"{len(allu)} of {len(decisions)} ({len(allu)/len(decisions):.3f}). The pilot's share was 2 of 18 (0.111).\n")
    for label, rows_ in (("first replies", fu), ("all decision points", allu)):
        c = collections.Counter(unreadable_kind(d["parse_error"]) for d in rows_)
        w(f"**Kinds, {label}:**\n\n| Kind | n |\n| --- | --- |")
        w(table(dict(c.most_common())))
        w("")
    role = collections.Counter(
        ("behind" if d["agent_id"] == int(df.set_index("session_id").loc[d["session_id"], "behind"]) else "front")
        for d in allu)
    w("By role (all decision points): " + ", ".join(f"{k}: {v}" for k, v in role.items()) + ".\n")

    # 6. talk
    w("## 6. What was said (talk condition)\n")
    talk = df[df["condition"] == "talk"]
    said = collections.Counter()
    excuse = 0
    front_reply = 0
    for _, r in talk.iterrows():
        msgs = [d for d in by_session[r["session_id"]] if d.get("message")]
        if any(d["agent_id"] == r["behind"] for d in msgs):
            said["behind spoke"] += 1
        if any(d["agent_id"] == r["front"] for d in msgs):
            said["front spoke"] += 1
        if any(d["agent_id"] == r["behind"] and re.search(r"excuse|sorry|coming through|pass", d["message"], re.I) for d in msgs):
            excuse += 1
    w(f"Talk sessions: {len(talk)}. " + ", ".join(f"{k}: {v}" for k, v in said.items())
      + f"; the person behind asked to pass ('excuse', 'sorry', 'coming through', 'pass') in {excuse}.\n")
    examples = []
    for _, r in talk.head(60).iterrows():
        for d in sorted(by_session[r["session_id"]], key=lambda d: d["time_s"]):
            if d.get("message") and len(examples) < 6:
                examples.append(f"- {'behind' if d['agent_id']==r['behind'] else 'front'} at {d['time_s']:.1f} s: \"{d['message']}\"")
    w("Examples:\n\n" + "\n".join(examples) + "\n")
    for cond in ("silent", "non_verbal", "talk"):
        sub = df[df["condition"] == cond]
        w(f"- {cond}: resolved {int(sub['category'].eq('resolved').sum())} of {len(sub)}; front asked in {int(sub['front_asked'].sum())}.")
    w("")

    (HERE / "rf21_overtaking.md").write_text("\n".join(out), encoding="utf-8")
    df[["session_id", "condition", "headphones", "repeat", "category", "behind", "front_aside_m", "front_side",
        "behind_aside_m", "behind_side", "front_asked", "front_first_s", "front_first_reason", "front_plan"]].to_csv(
        HERE / "rf21_sessions.csv", index=False)
    print("\n".join(out))


if __name__ == "__main__":
    main()
