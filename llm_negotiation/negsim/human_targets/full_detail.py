"""Full detail out to 10 m: RF-57 run 1 (``llm_view_v1``) against RF-61 (``llm_view_v2``) (issue #169).

    python -m negsim.human_targets.full_detail                  # writes runs/rf61_round1_head_on_full_detail/analysis/
    python -m negsim.human_targets.full_detail --runs runs_mock  # the same on a mock rehearsal

Reads finished runs only; no model is called. RF-61 is RF-57 run 1's 272 silent sessions with one change:
everyone in view is described in full, so someone 5 to 10 m away is also told the other's speed, whether the
distance is shrinking, their body width and every change since the last look. Parts, all over the silent
design sessions (completed, no counterfactual pair), paired by session id:

* **Resolved** in ``plan_only``: all sessions, then by start (walking lines aligned, or 20 cm apart), by
  McNemar's exact test (RF-55's and RF-57's method).
* **Asking again and reading the replies:** decision points a session, and the share of decision points
  whose reply could not be read after the retries.
* **Who passes first, by assertiveness** (``assertiveness``'s functions; H7 at equal speeds).
* **The human targets** by RF-56's method (``recent.subject``, RF-37's judge unchanged).

How each pair started (towards the same wall or opposite walls) and whether they recovered is
``analysis.start_walls``'s, run on the two run folders.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Mapping, Optional, Sequence

from . import recent as N
from . import report as R
from ..probe.report import fisher_two_sided
from .assertiveness import HOLDS, assertive_first, mcnemar, rows
from .targets import TargetFile

BEFORE = ("rf57_v1view", "rf57_round1_head_on_trait_words", "RF-57 run 1, `llm_view_v1` (one short line from 5 to 10 m)")
AFTER = ("rf61_v2view", "rf61_round1_head_on_full_detail", "RF-61, `llm_view_v2` (full detail out to 10 m)")
#: The two starts of round 1 (``configs/resolution/rf57_round1_head_on_trait_words.yaml``).
STARTS = (("aligned", "head_on_de176842"), ("20 cm apart", "head_on_02dfbadb"))
STUDY = R.Study("rf61", "RF-57 run 1 and RF-61 against the human targets (issue #169, RF-61)", R.RUNS / AFTER[1] / "analysis", ("", ""))


def _resolved(row: Mapping[str, str]) -> bool:
    return row["resolved_plan_only"] == "True"


def asking(runs: Path, experiment: str, ids: Sequence[str]) -> dict[str, Any]:
    """Decision points a session, and how many replies could not be read after the retries."""
    points = unreadable = 0
    for session in ids:
        record = json.loads((runs / experiment / "sessions" / f"{session}.json").read_text(encoding="utf-8"))
        for point in record.get("decision_points", []):
            points += 1
            unreadable += point.get("parse_error") is not None
    return {"sessions": len(ids), "decision_points": points, "per_session": round(points / max(len(ids), 1), 3),
            "unreadable": unreadable, "unreadable_share": round(unreadable / max(points, 1), 4)}


def compare(runs: Path, before_run: Sequence[str] = BEFORE, after_run: Sequence[str] = AFTER) -> dict[str, Any]:
    """The paired comparison of two runs of the same sessions (RF-62, issue #171, reuses it)."""
    BEFORE, AFTER = before_run, after_run
    before, after = rows(runs, BEFORE[1]), rows(runs, AFTER[1])
    both = sorted(set(before) & set(after))
    first = [(assertive_first(before[s]), assertive_first(after[s])) for s in both]
    each = {name: {"first": sum(v is True for v in vals), "second": sum(v is False for v in vals)}
            for name, vals in ((BEFORE[0], [a for a, _ in first]), (AFTER[0], [b for _, b in first]))}
    return {
        "sessions_in_both": len(both),
        "resolved_paired": mcnemar([(_resolved(before[s]), _resolved(after[s])) for s in both]),
        "resolved_by_start": {label: mcnemar([(_resolved(before[s]), _resolved(after[s])) for s in both if s.startswith(f"S_{case}_")])
                              for label, case in STARTS},
        "asking": {BEFORE[0]: asking(runs, BEFORE[1], both), AFTER[0]: asking(runs, AFTER[1], both)},
        "assertive_first_each": each,
        "assertive_first_unpaired_fisher_p": round(fisher_two_sided(
            each[BEFORE[0]]["first"], each[BEFORE[0]]["second"], each[AFTER[0]]["first"], each[AFTER[0]]["second"]), 6),
        "assertive_first_paired": mcnemar([(a, b) for a, b in first if a is not None and b is not None]),
        "sessions_with_one_assertive": sum(sum(before[s][f"{p}_assertiveness"] == HOLDS for p in ("p1", "p2")) == 1 for s in both),
    }


TITLE = "# Full detail out to 10 m: RF-57 run 1 against RF-61 (issue #169)"


def markdown(file: TargetFile, summary: Mapping[str, Any], before_run: Sequence[str] = BEFORE,
             after_run: Sequence[str] = AFTER, title: str = TITLE) -> str:
    BEFORE, AFTER = before_run, after_run
    c, names = summary["compare"], list(summary["targets"]["subjects"])
    p = lambda m: "–" if m["p"] is None else f"{m['p']:.3g}"
    row = lambda label, m: f"| {label} | {m['n']} | {m['before']} | {m['after']} | {m['only_before']} | {m['only_after']} | {p(m)} |"
    a, f = c["assertive_first_each"], c["assertive_first_paired"]
    lines = [title, "",
             f"Targets: `{file.source}` (sha256 `{file.sha256[:12]}`), RF-37's judge unchanged. No model call.", "",
             f"Before: {BEFORE[2]}. After: {AFTER[2]}. Silent design sessions, paired by session id ({c['sessions_in_both']} in both).", "",
             "## Resolved by the plans (paired)", "",
             "| Sessions | n | Before | After | Lost | Gained | McNemar p |", "| --- | --- | --- | --- | --- | --- | --- |",
             row("all design", c["resolved_paired"]),
             *(row(f"start {label}", c["resolved_by_start"][label]) for label, _ in STARTS), "",
             "## Asking again, and replies that could not be read", "",
             "| Run | Sessions | Decision points | A session | Unreadable after retries |", "| --- | --- | --- | --- | --- |",
             *(f"| {label} | {v['sessions']} | {v['decision_points']} | {v['per_session']} | {v['unreadable']} ({v['unreadable_share']:.1%}) |"
               for label, v in ((BEFORE[2], c["asking"][BEFORE[0]]), (AFTER[2], c["asking"][AFTER[0]]))), "",
             "## Who passes first, by assertiveness (H7, equal speeds)", "",
             f"In the {c['sessions_with_one_assertive']} sessions with exactly one assertive person, resolved by the plans, where one person passed first:", "",
             "| Run | Assertive first | Assertive second |", "| --- | --- | --- |",
             f"| {BEFORE[2]} | {a[BEFORE[0]]['first']} | {a[BEFORE[0]]['second']} |",
             f"| {AFTER[2]} | {a[AFTER[0]]['first']} | {a[AFTER[0]]['second']} |", "",
             f"Unpaired, Fisher exact: p {c['assertive_first_unpaired_fisher_p']:.3g}. Paired (one passed first in both): n {f['n']}, "
             f"only before {f['only_before']}, only after {f['only_after']}, McNemar exact p {p(f)}.", "",
             "## The human targets (RF-56's method)", "",
             "| Target | " + " | ".join(names) + " |", "| --- |" + " --- |" * len(names)]
    for target in file.targets.values():
        cells = [R._cell(summary["targets"]["results"][target.id][n]) for n in names]
        lines.append(f"| {target.id}{' [setting differs]' if target.setting_differs else ''} | " + " | ".join(cells) + " |")
    lines += ["", "H7's trait tests (who passed first, the trait's level against the other's; Bonferroni threshold "
              f"{summary['targets']['results']['H7'][names[0]].get('threshold')}):", ""]
    for n in names:
        traits = summary["targets"]["results"]["H7"][n].get("traits", {})
        lines.append(f"- {n}: " + "; ".join(f"{t} {v['level_passed_first']} to {v['other_passed_first']} (p {v['p']:.3g})" for t, v in traits.items()))
    lines += ["", "Sides (both on own left / right): " + "; ".join(
        f"{n} {summary['targets']['subjects'][n]['sides']['left']} / {summary['targets']['subjects'][n]['sides']['right']}" for n in names)]
    return "\n".join(lines) + "\n"


def main(argv: Optional[Sequence[str]] = None, before_run: Sequence[str] = BEFORE, after_run: Sequence[str] = AFTER,
         study: Optional[R.Study] = None, title: str = TITLE, stem: str = "rf61_full_detail", doc: str = "") -> int:
    BEFORE, AFTER, STUDY_ = before_run, after_run, study or STUDY
    parser = argparse.ArgumentParser(description=(doc or __doc__).splitlines()[0])
    parser.add_argument("--runs", type=Path, default=R.RUNS, help="the folder holding both runs (default: runs/)")
    parser.add_argument("--out", type=Path, default=None, help=f"default: <runs>/{AFTER[1]}/analysis")
    args = parser.parse_args(argv)
    runs = args.runs.resolve()
    missing = [e for _, e, _ in (BEFORE, AFTER) if not (runs / e / "outcomes.csv").is_file()]
    if missing:
        parser.error(f"missing runs in {runs}: {', '.join(missing)}")
    out = args.out or runs / AFTER[1] / "analysis"
    saved = R.RUNS
    R.RUNS = runs  # recent.subject and report.step1_pairs read R.RUNS
    try:
        file = TargetFile.load(R.TARGETS)
        targets = R.evaluate(file, [N.subject(*BEFORE), N.subject(*AFTER)], STUDY_)
        targets.pop("pairs", None)
        summary = {"compare": compare(runs, BEFORE, AFTER), "targets": targets}
    finally:
        R.RUNS = saved
    out.mkdir(parents=True, exist_ok=True)
    (out / f"{stem}.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    (out / f"{stem}.md").write_text(markdown(file, summary, BEFORE, AFTER, title), encoding="utf-8")
    print(f"wrote {out / (stem + '.md')}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
