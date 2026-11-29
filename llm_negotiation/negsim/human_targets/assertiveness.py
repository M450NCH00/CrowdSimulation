"""Who passes first, by assertiveness: RF-55 (``resolve_factors_v2``) against RF-57 (``resolve_factors_v3``) (issue #161).

    python -m negsim.human_targets.assertiveness                  # writes runs/rf57_round1_head_on_trait_words/analysis/
    python -m negsim.human_targets.assertiveness --runs runs_mock  # the same on a mock rehearsal

Reads finished runs only; no model is called. Three parts:

* **The human targets** by RF-56's method (``recent.subject``, RF-37's judge unchanged): each run's silent
  design sessions that the plans resolved, H7 with its trait tests, and the other targets, so a change in
  H7 is not paid for elsewhere.
* **Paired by session** (the same people, seeds and order of asking): in the design sessions where exactly
  one person holds their ground and both runs' plans resolve, whether the assertive person passed first,
  RF-55 against RF-57, by McNemar's exact test (the discordant pairs, a two-sided sign test).
* **Resolved** in ``plan_only``, paired the same way over all design sessions.

Added after the run (2026-11-29, my choice, not planned): few sessions have one person passing first in
*both* runs (most resolved passes are ``together``), so the paired test has little to work with. The
unpaired counts are also tested, by Fisher's exact test, with each run's share of passes made together.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any, Mapping, Optional, Sequence

from . import recent as N
from . import report as R
from ..probe.report import fisher_two_sided
from .judge import sign_test
from .targets import TargetFile

BEFORE = ("rf55_v2", "rf55_round1_head_on_short_moved", "RF-55, `resolve_factors_v2` (\"tend to hold your ground\")")
AFTER = ("rf57_v3", "rf57_round1_head_on_trait_words", "RF-57, `resolve_factors_v3` (\"confident and assertive\")")
HOLDS = "holds_ground"


def rows(runs: Path, experiment: str) -> dict[str, dict[str, str]]:
    """The completed silent design sessions (no counterfactual pair), by session id."""
    with (runs / experiment / "outcomes.csv").open(encoding="utf-8", newline="") as handle:
        return {r["session_id"]: r for r in csv.DictReader(handle)
                if r["condition"] == N.CONDITION and r["outcome"] == "completed" and "_x" not in r["session_id"]}


def assertive_first(row: Mapping[str, str]) -> Optional[bool]:
    """In a session with exactly one person who holds their ground and resolved by the plans: did that
    person pass first? ``None`` otherwise (unresolved, both or neither assertive, together or no one)."""
    holds = [p for p in ("p1", "p2") if row[f"{p}_assertiveness"] == HOLDS]
    if len(holds) != 1 or row["resolved_plan_only"] != "True" or not row["who_passed_first_plan_only"].isdigit():
        return None
    return int(row["who_passed_first_plan_only"]) == int(row[f"{holds[0]}_agent"])


def mcnemar(pairs: Sequence[tuple[bool, bool]]) -> dict[str, Any]:
    """``before``-only and ``after``-only counts, and the exact two-sided test on them."""
    only_before = sum(a and not b for a, b in pairs)
    only_after = sum(b and not a for a, b in pairs)
    return {"n": len(pairs), "before": sum(a for a, _ in pairs), "after": sum(b for _, b in pairs),
            "only_before": only_before, "only_after": only_after,
            "p": round(sign_test(only_before, only_after), 6) if only_before + only_after else None}


def compare(runs: Path) -> dict[str, Any]:
    before, after = rows(runs, BEFORE[1]), rows(runs, AFTER[1])
    both = sorted(set(before) & set(after))
    first = [(assertive_first(before[s]), assertive_first(after[s])) for s in both]
    one_assertive = [s for s in both if sum(before[s][f"{p}_assertiveness"] == HOLDS for p in ("p1", "p2")) == 1]
    return {
        "sessions_in_both": len(both),
        "sessions_with_one_assertive": len(one_assertive),
        "assertive_first_each": {
            name: {"first": sum(v is True for v in vals), "second": sum(v is False for v in vals)}
            for name, vals in ((BEFORE[0], [a for a, _ in first]), (AFTER[0], [b for _, b in first]))},
        "assertive_first_unpaired_fisher_p": round(fisher_two_sided(
            *(n for vals in ([a for a, _ in first], [b for _, b in first]) for n in (sum(v is True for v in vals), sum(v is False for v in vals)))), 6),
        "passes_with_one_assertive": {
            name: {"one_first": sum(r[s]["who_passed_first_plan_only"].isdigit() for s in one_assertive if r[s]["resolved_plan_only"] == "True"),
                   "together": sum(r[s]["who_passed_first_plan_only"] == "together" for s in one_assertive if r[s]["resolved_plan_only"] == "True")}
            for name, r in ((BEFORE[0], before), (AFTER[0], after))},
        "assertive_first_paired": mcnemar([(a, b) for a, b in first if a is not None and b is not None]),
        "resolved_paired": mcnemar([(before[s]["resolved_plan_only"] == "True", after[s]["resolved_plan_only"] == "True") for s in both]),
        "resolved_with_one_assertive_paired": mcnemar([(before[s]["resolved_plan_only"] == "True", after[s]["resolved_plan_only"] == "True")
                                                       for s in one_assertive]),
    }


def markdown(file: TargetFile, summary: Mapping[str, Any]) -> str:
    c, names = summary["compare"], list(summary["targets"]["subjects"])
    a, f, r, r1 = c["assertive_first_each"], c["assertive_first_paired"], c["resolved_paired"], c["resolved_with_one_assertive_paired"]
    p = lambda m: "–" if m["p"] is None else f"{m['p']:.3g}"
    lines = [f"# Who passes first, by assertiveness: RF-55 against RF-57 (issue #161)", "",
             f"Targets: `{file.source}` (sha256 `{file.sha256[:12]}`), RF-37's judge unchanged. No model call.", "",
             f"Before: {BEFORE[2]}. After: {AFTER[2]}. Silent design sessions, paired by session id ({c['sessions_in_both']} in both;",
             f"{c['sessions_with_one_assertive']} with exactly one person who holds their ground).", "",
             "## The assertive person passes first", "",
             "In sessions with exactly one assertive person, resolved by the plans, where one person passed first:", "",
             "| Run | Assertive first | Assertive second |", "| --- | --- | --- |",
             f"| {BEFORE[2]} | {a[BEFORE[0]]['first']} | {a[BEFORE[0]]['second']} |",
             f"| {AFTER[2]} | {a[AFTER[0]]['first']} | {a[AFTER[0]]['second']} |", "",
             f"Unpaired, Fisher exact (added after the run): p {c['assertive_first_unpaired_fisher_p']:.3g}. Resolved passes in these "
             "sessions with one person first / together: " + "; ".join(
                 f"{n} {v['one_first']} / {v['together']}" for n, v in c["passes_with_one_assertive"].items()) + ".", "",
             f"Paired (resolved in both, one passed first in both): n {f['n']}; assertive first {f['before']} before, {f['after']} after;",
             f"first only before {f['only_before']}, only after {f['only_after']}; McNemar exact p {p(f)}.", "",
             "## Resolved by the plans (paired)", "",
             "| Sessions | n | Before | After | Lost | Gained | p |", "| --- | --- | --- | --- | --- | --- | --- |",
             f"| all design | {r['n']} | {r['before']} | {r['after']} | {r['only_before']} | {r['only_after']} | {p(r)} |",
             f"| one assertive | {r1['n']} | {r1['before']} | {r1['after']} | {r1['only_before']} | {r1['only_after']} | {p(r1)} |", "",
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


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--runs", type=Path, default=R.RUNS, help="the folder holding both runs (default: runs/)")
    parser.add_argument("--out", type=Path, default=None, help="default: <runs>/rf57_round1_head_on_trait_words/analysis")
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
        found = [N.subject(*BEFORE), N.subject(*AFTER)]
        targets = R.evaluate(file, found, N.STUDY)
        targets.pop("pairs", None)
        summary = {"compare": compare(runs), "targets": targets}
    finally:
        R.RUNS = saved
    out.mkdir(parents=True, exist_ok=True)
    (out / "rf57_assertiveness.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    (out / "rf57_assertiveness.md").write_text(markdown(file, summary), encoding="utf-8")
    print(f"wrote {out / 'rf57_assertiveness.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
