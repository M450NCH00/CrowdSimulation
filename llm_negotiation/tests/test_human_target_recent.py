"""Issue #159 (RF-56): the recent runs against the human targets, and the paired table."""

from __future__ import annotations

import csv

import pytest

from negsim.human_targets import recent as N
from negsim.human_targets import report as R


def _pair(session, distance, deviations=(0.4, 0.6), turning=(4.0, None), changes=(0.2, 0.4)):
    total = sum(deviations)
    per_agent = {str(i): {"lateral_deviation_max_m": deviations[i], "lateral_share": deviations[i] / total,
                          "turning_start_m": turning[i], "speed_change_mps": changes[i]} for i in (0, 1)}
    return {"session_id": session, "measures": {"min_centre_distance_m": distance, "per_agent": per_agent}}


def test_design_sessions_leave_out_the_counterfactual_pairs_and_other_conditions(tmp_path, monkeypatch):
    folder = tmp_path / "exp"
    folder.mkdir()
    with (folder / "outcomes.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, ["session_id", "condition", "outcome"])
        writer.writeheader()
        for row in (("S_a_r1", "silent", "completed"), ("S_a_x1_r1", "silent", "completed"),
                    ("T_a_r1", "talk", "completed"), ("S_b_r2", "silent", "error")):
            writer.writerow(dict(zip(("session_id", "condition", "outcome"), row)))
    monkeypatch.setattr(R, "RUNS", tmp_path)
    assert N.design_ids("exp") == {"S_a_r1"}


def test_the_subjects_are_the_four_runs_silent():
    assert [e for _, e, _ in N.RECENT] == ["rf40_round1_head_on_turn_taking", "rf54_round1_head_on_sideways_gap",
                                           "rf55_round1_head_on_short_moved", "rf53_stage2_pilot_thinking"]
    assert N.CONDITION == "silent"
    names = {name for name, _, _ in N.RECENT}
    assert all(a in names and b in names for a, b in N.PAIRED)


def test_paired_compares_only_the_sessions_both_resolved():
    a = R.Subject("a", [_pair("s1", 0.9), _pair("s2", 0.8), _pair("only_a", 0.1)], [], [])
    b = R.Subject("b", [_pair("s1", 1.0, changes=(0.0, 0.0)), _pair("s2", 0.8, deviations=(0.1, 0.1)), _pair("only_b", 2.0)], [], [])
    out = N.paired(a, b)
    assert out["sessions_resolved_in_both"] == 2
    d = out["measures"]["min_centre_distance_m"]
    assert (d["n"], d["mean_a"], d["mean_b"], d["b_higher"], d["b_lower"]) == (2, 0.85, 0.9, 1, 0)  # s2 a tie: dropped
    assert d["p"] == pytest.approx(1.0)
    lateral = out["measures"]["lateral_total_m"]
    assert (lateral["mean_a"], lateral["mean_b"], lateral["b_higher"], lateral["b_lower"]) == (1.0, 0.6, 0, 1)
    assert out["measures"]["lateral_larger_share"]["mean_b"] == pytest.approx(0.55, abs=1e-4)
    assert out["measures"]["turning_start_m"]["mean_a"] == 4.0  # the one who did not turn is left out of the mean
    speed = out["measures"]["speed_change_mps"]
    assert (speed["mean_a"], speed["mean_b"], speed["b_lower"]) == (0.3, 0.15, 1)


def test_paired_with_no_common_session_has_no_p():
    out = N.paired(R.Subject("a", [_pair("s1", 0.9)], [], []), R.Subject("b", [_pair("s2", 0.9)], [], []))
    assert out["sessions_resolved_in_both"] == 0
    assert out["measures"]["min_centre_distance_m"] == {"n": 0, "mean_a": None, "mean_b": None, "median_b_minus_a": None,
                                                          "b_higher": 0, "b_lower": 0, "p": None}


def test_the_report_refuses_when_a_run_is_missing(tmp_path, monkeypatch):
    monkeypatch.setattr(R, "RUNS", tmp_path)
    with pytest.raises(SystemExit):
        N.main(["--out", str(tmp_path / "out")])
    assert not (tmp_path / "out").exists()


def test_rf37s_study_is_unchanged_by_the_new_one():
    # rf60 and rf60_cane since issue #168; rf66 and rf66_cane since issue #180; rf67 and rf67_cane since issue #182
    assert set(R.STUDIES) == {"rf37", "rf38", "rf60", "rf60_cane", "rf66", "rf66_cane", "rf67", "rf67_cane"}
    assert N.STUDY.key == "rf56" and N.STUDY.one_with is None and N.STUDY.flows == ()
