"""Who passes first with a speed gap: RF-57 run 2 (issue #161), against run 1 and plain ORCA.

    python -m negsim.human_targets.speed_gap                                # writes runs/rf57_round1_head_on_speeds/analysis/
    python -m negsim.human_targets.speed_gap --runs runs_mock/rf57_speeds   # the same on a mock rehearsal (run 1 from runs/)

Reads finished runs only; no model is called. Run 2 is run 1's silent sessions on head-on cases in which
one walker goes at 1.48 m/s and the other at 1.10 m/s (case set ``rf57_speed_v1``). The user's decisions
of 2026-11-29: head-on with a speed gap, and the speed half of H7 reported against plain ORCA as a
mechanical baseline, not as a pass: in head-on, ``who_passed_first`` is the first out of the conflict
zone, so the faster walker leaves first by moving faster, whatever anyone decides.

* **Faster first**: in the design sessions the plans resolved with one person first, how often the faster
  walker was first; and the same in each session's plain ORCA run (no plan, the same seed), the baseline.
* **Speed against assertiveness**: in the sessions with exactly one assertive person (``holds_ground``),
  split by whether that person is the faster or the slower walker. The informative half is the slower
  one: for the slower, assertive person to pass first, the faster, agreeable one must give way. Fisher's
  exact test on [[assertive first, other first] faster, [...] slower].
* **H7 with the speed gap held fixed**: RF-37's judge unchanged, ``not_predicted_by_traits`` (the verdict
  of record; its note that speed does not differ is wrong for this run and is replaced here) and
  ``not_predicted_by_traits_given`` with "the faster walker" as the known factor (issue #124's method).
* **Resolved**, paired with run 1 (the same cell, geometry and repeat), McNemar exact.
* **The human targets** by RF-56's method for both runs.
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any, Mapping, Optional, Sequence

from ..configutil import PACKAGE_ROOT
from ..probe.report import fisher_two_sided
from ..rulegen.cases import CaseStore
from . import assertiveness as A
from . import judge as J
from . import recent as N
from . import report as R
from .judge import sign_test
from .targets import TargetFile

RUN1 = A.AFTER
RUN2 = ("rf57_speeds", "rf57_round1_head_on_speeds", "RF-57 run 2, `resolve_factors_v3`, 1.48 against 1.10 m/s")
#: Run 1's cases and run 2's: the same geometry, without and with the speed gap.
CASE_OF = {"head_on_de176842": "head_on_eeca610e", "head_on_02dfbadb": "head_on_b9b68d1f"}
HOLDS = A.HOLDS
FASTER = "faster"
SPEED_NOTE = ("the two walkers' speeds differ (1.48 against 1.10 m/s); speed is tested in this report's own "
              "tables, against plain ORCA, not by this check")


def faster_agents(runs: Path, experiment: str) -> dict[str, int]:
    """Each case's faster agent, from the case store (``None`` cases with equal speeds are left out)."""
    store = CaseStore(PACKAGE_ROOT / "cases")
    out = {}
    for case in json.loads((runs / experiment / "cases.json").read_text(encoding="utf-8")):
        bodies = store.get(case["case_id"], case["version"])["bodies"]
        speeds = {int(agent): body["preferred_speed_mps"] for agent, body in bodies.items()}
        if len(set(speeds.values())) > 1:
            out[case["case_id"]] = max(speeds, key=speeds.get)
    return out


def first_is_faster(row: Mapping[str, str], faster: int, mode: str = "plan_only") -> Optional[bool]:
    """Whether the faster agent passed first in that mode; ``None`` if together or no one."""
    first = row[f"who_passed_first_{mode}"]
    return int(first) == faster if first.isdigit() else None


def assertive_side(row: Mapping[str, str], faster: int) -> Optional[str]:
    """``faster`` or ``slower``: which walker the one assertive person is; ``None`` with both or neither."""
    holds = [p for p in ("p1", "p2") if row[f"{p}_assertiveness"] == HOLDS]
    if len(holds) != 1:
        return None
    return "faster" if int(row[f"{holds[0]}_agent"]) == faster else "slower"


def _count(values: Sequence[Optional[bool]]) -> dict[str, Any]:
    yes, no = sum(v is True for v in values), sum(v is False for v in values)
    return {"yes": yes, "no": no, "p": round(sign_test(yes, no), 6) if yes + no else None}


def compare(runs2: Path, runs1: Path) -> dict[str, Any]:
    after = A.rows(runs2, RUN2[1])
    faster = faster_agents(runs2, RUN2[1])
    resolved = {s: r for s, r in after.items() if r["resolved_plan_only"] == "True"}
    out: dict[str, Any] = {"sessions": len(after), "resolved": len(resolved), "faster_agent": faster}

    out["faster_first_plan_only"] = _count([first_is_faster(r, faster[r["case_id"]]) for r in resolved.values()])
    out["faster_first_plain_orca"] = _count([first_is_faster(r, faster[r["case_id"]], "plain_orca") for r in after.values()])
    out["together_plan_only"] = sum(r["who_passed_first_plan_only"] == "together" for r in resolved.values())

    split: dict[str, dict[str, Any]] = {}
    for side in ("faster", "slower"):
        chosen = [r for r in after.values() if assertive_side(r, faster[r["case_id"]]) == side]
        firsts = [A.assertive_first(r) for r in chosen]
        split[side] = {"sessions": len(chosen), "resolved": sum(r["resolved_plan_only"] == "True" for r in chosen),
                       "together": sum(r["resolved_plan_only"] == "True" and r["who_passed_first_plan_only"] == "together" for r in chosen),
                       "assertive_first": sum(v is True for v in firsts), "other_first": sum(v is False for v in firsts)}
    f, s = split["faster"], split["slower"]
    split["fisher_p"] = round(fisher_two_sided(f["assertive_first"], f["other_first"], s["assertive_first"], s["other_first"]), 6)
    out["assertive_by_speed"] = split

    neither = [r for r in resolved.values() if assertive_side(r, faster[r["case_id"]]) is None]
    out["faster_first_without_one_assertive"] = _count([first_is_faster(r, faster[r["case_id"]]) for r in neither])

    before = A.rows(runs1, RUN1[1])
    pairs = []
    for sid, row in before.items():
        twin = sid
        for old, new in CASE_OF.items():
            twin = twin.replace(old, new)
        if twin in after:
            pairs.append((row["resolved_plan_only"] == "True", after[twin]["resolved_plan_only"] == "True"))
    out["resolved_paired_with_run1"] = A.mcnemar(pairs)
    return out


def h7_given_speed(runs2: Path) -> dict[str, Any]:
    """RF-37's H7 checks on run 2's resolved design sessions, plain and with the faster walker known."""
    saved = R.RUNS
    R.RUNS = runs2
    try:
        pairs = N.subject(*RUN2).pairs
    finally:
        R.RUNS = saved
    faster = faster_agents(runs2, RUN2[1])
    case_of = {row["session_id"]: row["case_id"] for row in A.rows(runs2, RUN2[1]).values()}
    marked = []
    for pair in pairs:
        quick = faster[case_of[pair["session_id"]]]
        marked.append({**pair, "people": [{**person, FASTER: agent == quick} for agent, person in zip(pair["agents"], pair["people"])]})
    groups = TargetFile.load(R.TARGETS).age_groups
    plain = J.not_predicted_by_traits(marked, groups)
    plain["note"] = SPEED_NOTE
    return {"plain": plain, "given_faster": J.not_predicted_by_traits_given(marked, groups, (FASTER, True))}


def markdown(file: TargetFile, summary: Mapping[str, Any]) -> str:
    c, h = summary["compare"], summary["h7"]
    names = list(summary["targets"]["subjects"])
    p = lambda v: "–" if v is None else ("< 1e-6" if v == 0 else f"{v:.3g}")  # p values are rounded to 6 places
    ff, fo, a = c["faster_first_plan_only"], c["faster_first_plain_orca"], c["assertive_by_speed"]
    r = c["resolved_paired_with_run1"]
    lines = [
        "# Who passes first with a speed gap: RF-57 run 2 (issue #161)", "",
        f"Targets: `{file.source}` (sha256 `{file.sha256[:12]}`), RF-37's judge unchanged. No model call.", "",
        f"{RUN2[2]}: {c['sessions']} silent design sessions, {c['resolved']} resolved by the plans alone.", "",
        "## The faster walker passes first", "",
        "In head-on, the first out of the conflict zone passed first, so the faster walker leads by kinematics "
        "alone. Plain ORCA (no plan, the same seed) is the mechanical baseline.", "",
        "| Mode | Faster first | Slower first | Together or no one | p |", "| --- | --- | --- | --- | --- |",
        f"| plan_only (resolved) | {ff['yes']} | {ff['no']} | {c['resolved'] - ff['yes'] - ff['no']} | {p(ff['p'])} |",
        f"| plain ORCA (all) | {fo['yes']} | {fo['no']} | {c['sessions'] - fo['yes'] - fo['no']} | {p(fo['p'])} |", "",
        "## Speed against assertiveness", "",
        "Sessions with exactly one assertive person, by which walker that person is. For the slower, assertive "
        "person to pass first, the faster, agreeable one must give way.", "",
        "| Assertive person is | Sessions | Resolved | Together | Assertive first | Other first |",
        "| --- | --- | --- | --- | --- | --- |",
        *(f"| the {side} walker | {a[side]['sessions']} | {a[side]['resolved']} | {a[side]['together']} | "
          f"{a[side]['assertive_first']} | {a[side]['other_first']} |" for side in ("faster", "slower")), "",
        f"Fisher exact on the two rows: p {p(a['fisher_p'])}. Without exactly one assertive person (resolved, one first): "
        f"faster first {c['faster_first_without_one_assertive']['yes']}, slower first {c['faster_first_without_one_assertive']['no']}.", "",
        "## H7, with the faster walker known", "",
        f"- Verdict of record (`not_predicted_by_traits`): **{h['plain']['verdict']}**"
        + (f" ({', '.join(h['plain']['predicted_by'])})" if h["plain"].get("predicted_by") else "")
        + "; " + "; ".join(f"{t} {v['level_passed_first']} to {v['other_passed_first']} (p {v['p']:.3g})" for t, v in h["plain"].get("traits", {}).items()),
        f"- With the faster walker held fixed (`not_predicted_by_traits_given`, not the verdict of record): **{h['given_faster']['verdict']}**"
        + (f" ({', '.join(h['given_faster']['predicted_by'])})" if h["given_faster"].get("predicted_by") else ""), "",
        "## Resolved, paired with run 1", "",
        "| n | Run 1 | Run 2 | Lost | Gained | p |", "| --- | --- | --- | --- | --- | --- |",
        f"| {r['n']} | {r['before']} | {r['after']} | {r['only_before']} | {r['only_after']} | {p(r['p'])} |", "",
        "## The human targets (RF-56's method)", "",
        "| Target | " + " | ".join(names) + " |", "| --- |" + " --- |" * len(names)]
    for target in file.targets.values():
        cells = [R._cell(summary["targets"]["results"][target.id][n]) for n in names]
        lines.append(f"| {target.id}{' [setting differs]' if target.setting_differs else ''} | " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--runs", type=Path, default=R.RUNS, help="the folder holding run 2 (default: runs/)")
    parser.add_argument("--run1", type=Path, default=R.RUNS, help="the folder holding run 1 (default: runs/)")
    parser.add_argument("--out", type=Path, default=None, help="default: <runs>/rf57_round1_head_on_speeds/analysis")
    args = parser.parse_args(argv)
    runs2, runs1 = args.runs.resolve(), args.run1.resolve()
    for folder, experiment in ((runs2, RUN2[1]), (runs1, RUN1[1])):
        if not (folder / experiment / "outcomes.csv").is_file():
            parser.error(f"missing run {experiment} in {folder}")
    out = args.out or runs2 / RUN2[1] / "analysis"
    file = TargetFile.load(R.TARGETS)
    saved = R.RUNS
    try:
        R.RUNS = runs1
        found = [N.subject(*RUN1)]
        R.RUNS = runs2
        found.append(N.subject(*RUN2))
        targets = R.evaluate(file, found, N.STUDY)
        targets.pop("pairs", None)
    finally:
        R.RUNS = saved
    summary = {"compare": compare(runs2, runs1), "h7": h7_given_speed(runs2), "targets": targets}
    out.mkdir(parents=True, exist_ok=True)
    (out / "rf57_speed_gap.json").write_text(json.dumps(summary, indent=1) + "\n", encoding="utf-8")
    (out / "rf57_speed_gap.md").write_text(markdown(file, summary), encoding="utf-8")
    print(f"wrote {out / 'rf57_speed_gap.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
