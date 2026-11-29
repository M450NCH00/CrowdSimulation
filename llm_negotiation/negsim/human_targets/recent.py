"""RF-40, RF-54, RF-55 and RF-53's thinking pilot against the human targets (issue #159, RF-56).

    python -m negsim.human_targets.recent      # writes runs/rf56_human_targets_recent/{summary.json,report.md}

Reads finished runs only; no simulation is run and no model is called. RF-37's targets, measures and
judge are used unchanged (``report.evaluate``, ``report.step1_pairs``); only the subjects differ:

* each run's **silent design sessions** (every repeat, the counterfactual pairs ``_x`` left out, completed
  only), as RF-54 and RF-55 compared them (``analysis.start_walls.design_sessions``);
* of those, the sessions the plans alone resolved (``resolved_plan_only``), measured on their
  ``plan_only`` replays, as RF-37 measured Step 1's agents.

A run that resolves more is measured on more, and perhaps harder, sessions. So the report adds a **paired
table**: in the sessions both runs resolved, each per-pair measure compared session by session by the exact
two-sided sign test (ties dropped), with the median difference.
"""

from __future__ import annotations

import argparse
import csv
import json
import statistics
from pathlib import Path
from typing import Any, Callable, Mapping, Optional, Sequence

from . import judge as J
from . import report as R
from .targets import TargetFile

OUT = R.RUNS / "rf56_human_targets_recent"
CONDITION = "silent"
#: (subject, experiment, label). RF-53's pilot is repeat 1 and the pairs only, with thinking on.
RECENT = (("rf40_v9", "rf40_round1_head_on_turn_taking", "RF-40, `resolve_v9`"),
          ("rf54_v11", "rf54_round1_head_on_sideways_gap", "RF-54, `resolve_v11`"),
          ("rf55_v12", "rf55_round1_head_on_short_moved", "RF-55, `resolve_v12`"),
          ("rf53_v9_thinking", "rf53_stage2_pilot_thinking", "RF-53 pilot, `resolve_v9`, thinking on (repeat 1)"))
#: The paired comparisons: (earlier, later).
PAIRED = (("rf40_v9", "rf55_v12"), ("rf40_v9", "rf54_v11"), ("rf54_v11", "rf55_v12"), ("rf40_v9", "rf53_v9_thinking"))
STUDY = R.Study("rf56", "RF-40, RF-54, RF-55 and RF-53's thinking pilot against the human targets (issue #159, RF-56)",
                OUT, ("", ""))


def design_ids(experiment: str, condition: str = CONDITION) -> set[str]:
    """The run's completed design sessions in ``condition`` (``analysis.start_walls.design_sessions``'s rule)."""
    with (R.RUNS / experiment / "outcomes.csv").open(encoding="utf-8", newline="") as handle:
        return {r["session_id"] for r in csv.DictReader(handle)
                if r["condition"] == condition and r["outcome"] == "completed" and "_x" not in r["session_id"]}


def subject(name: str, experiment: str, label: str) -> R.Subject:
    ids = design_ids(experiment)
    pairs, _ = R.step1_pairs(experiment, CONDITION)
    pairs = [p for p in pairs if p["session_id"] in ids]
    return R.Subject(name, pairs, [], [], f"{label}: {len(pairs)} of {len(ids)} silent design sessions resolved by the plans alone")


def subjects(recent: Sequence[tuple[str, str, str]] = RECENT) -> list[R.Subject]:
    return [subject(*entry) for entry in recent]


# --- the paired table ---------------------------------------------------------------------------


def _per_agent(pair: Mapping[str, Any], key: str, combine: Callable[[list[float]], float]) -> Optional[float]:
    values = [v[key] for v in pair["measures"]["per_agent"].values() if v.get(key) is not None]
    return round(combine(values), 6) if values else None


#: Per-pair measures compared session by session: (key, label, how a pair's value is read).
PAIR_MEASURES: tuple[tuple[str, str, Callable[[Mapping[str, Any]], Optional[float]]], ...] = (
    ("min_centre_distance_m", "Pass distance, centre to centre (m)", lambda p: p["measures"]["min_centre_distance_m"]),
    ("lateral_total_m", "Lateral deviation, both together (m)", lambda p: _per_agent(p, "lateral_deviation_max_m", sum)),
    ("lateral_larger_share", "Share of the deviation taken by the one who deviated more",
     lambda p: _per_agent(p, "lateral_share", max)),
    ("turning_start_m", "Start of turning before the closest point, mean of the two (m)",
     lambda p: _per_agent(p, "turning_start_m", statistics.fmean)),
    ("speed_change_mps", "Speed change, mean of the two (m/s)", lambda p: _per_agent(p, "speed_change_mps", statistics.fmean)),
)


def paired(a: R.Subject, b: R.Subject) -> dict[str, Any]:
    """Each measure in the sessions both subjects resolved: n, the two means, the median of b - a, and
    the exact sign test (b larger against b smaller; ties dropped)."""
    left = {p["session_id"]: p for p in a.pairs}
    right = {p["session_id"]: p for p in b.pairs}
    both = sorted(set(left) & set(right))
    out: dict[str, Any] = {"a": a.name, "b": b.name, "sessions_resolved_in_both": len(both), "measures": {}}
    for key, _, read in PAIR_MEASURES:
        values = [(read(left[s]), read(right[s])) for s in both]
        values = [(x, y) for x, y in values if x is not None and y is not None]
        diffs = [y - x for x, y in values]
        higher, lower = sum(d > 1e-9 for d in diffs), sum(d < -1e-9 for d in diffs)
        out["measures"][key] = {
            "n": len(values), "mean_a": J._mean(x for x, _ in values), "mean_b": J._mean(y for _, y in values),
            "median_b_minus_a": round(statistics.median(diffs), 4) if diffs else None,
            "b_higher": higher, "b_lower": lower, "p": round(J.sign_test(higher, lower), 6) if higher + lower else None,
        }
    return out


def paired_markdown(summary: Mapping[str, Any]) -> list[str]:
    labels = {name: label for name, _, label in RECENT}
    lines = ["", "## Paired: the same sessions, resolved in both runs", "",
             "A run that resolves more is judged above on more sessions, perhaps the harder ones. Here each measure is",
             "compared session by session, in the sessions both runs' plans resolved (same people, seeds and order of",
             "asking): the two means, the median of the later run minus the earlier, how many sessions went up and down,",
             "and the exact two-sided sign test (ties dropped). Not a human target; it says what changed.", ""]
    for entry in summary["paired"]:
        lines += [f"**{labels[entry['b']]} against {labels[entry['a']]}**: {entry['sessions_resolved_in_both']} sessions resolved in both.", "",
                  "| Measure | n | Earlier | Later | Median later minus earlier | Up / down | p |", "| --- | --- | --- | --- | --- | --- | --- |"]
        for key, label, _ in PAIR_MEASURES:
            m = entry["measures"][key]
            p = "–" if m["p"] is None else f"{m['p']:.3g}"
            lines.append(f"| {label} | {m['n']} | {m['mean_a']} | {m['mean_b']} | {m['median_b_minus_a']} | {m['b_higher']} / {m['b_lower']} | {p} |")
        lines.append("")
    return lines


def evaluate(file: TargetFile, found: Sequence[R.Subject]) -> dict[str, Any]:
    summary = R.evaluate(file, found, STUDY)
    by_name = {s.name: s for s in found}
    summary["paired"] = [paired(by_name[a], by_name[b]) for a, b in PAIRED if a in by_name and b in by_name]
    return summary


def report_markdown(file: TargetFile, summary: Mapping[str, Any]) -> str:
    text = R.report_markdown(file, summary, STUDY)
    head, sep, rest = text.partition("## The targets")
    return head.rstrip("\n") + "\n" + "\n".join(paired_markdown(summary)) + "\n" + sep + rest


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args(argv)
    missing = [e for _, e, _ in RECENT if not (R.RUNS / e / "outcomes.csv").is_file()]
    if missing:
        parser.error(f"missing runs: {', '.join(missing)}")
    file = TargetFile.load(R.TARGETS)
    summary = evaluate(file, subjects())
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "summary.json").write_text(json.dumps(summary, indent=1, sort_keys=False) + "\n", encoding="utf-8")
    (args.out / "report.md").write_text(report_markdown(file, summary), encoding="utf-8")
    print(f"wrote {args.out / 'report.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
