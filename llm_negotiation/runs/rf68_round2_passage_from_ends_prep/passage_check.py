"""Issue #185 (RF-68): can scripted plans resolve the passage met from its two ends, in plan_only, under keep_line_replan?

As RF-19's runs/rf19_round2_passage_screening_prep/passage_check.py: a few hand-written plan pairs through the
executor, with the test suite's run_plans helper (tests/test_execute.py), plans given at 0 s (the cases' start), on
passage_from_ends_v2's two layouts (rf68_passage_v2; each starts on the centre line): each 2 m before its own end, and agent 0 1 m / agent 1 3 m.
A is agent 0 (west), B agent 1 (east). No model call. From llm_negotiation/:

    PYTHONPATH=. python runs/rf68_round2_passage_from_ends_prep/passage_check.py > runs/rf68_round2_passage_from_ends_prep/passage_check.txt
"""
import sys
sys.path.insert(0, "tests")
from test_execute import run_plans, X

WAIT = {"speed_mps": 0, "until": "other_passes"}
layouts = {"symmetric [2, 2]": [2.0, 2.0], "asymmetric [1, 3]": [1.0, 3.0]}
plans = {
    "both walk on": {0: [], 1: []},
    "A stops where it is until B passes; B walks on": {0: [WAIT], 1: []},
    "B stops where it is until A passes; A walks on": {0: [], 1: [WAIT]},
    "B walks to 3 m from A, then stops until A passes; A walks on": {0: [], 1: [{"speed_mps": 1.3, "until": {"at_distance_m": 3.0}}, WAIT]},
    "A steps 0.6 m right, slowly, then waits until B passes; B walks on": {
        0: [{"sidestep": {"to": "right", "metres": 0.6}, "speed_mps": 0.6, "until": {"seconds": 2}}, WAIT], 1: []},
    "B steps 0.6 m right, slowly, then waits until A passes; A walks on": {
        0: [], 1: [{"sidestep": {"to": "right", "metres": 0.6}, "speed_mps": 0.6, "until": {"seconds": 2}}, WAIT]},
    "A turns 90 deg right at 0.5 m/s for 1 s, then waits until B passes; B walks on": {
        0: [{"turn": {"to": "right", "degrees": 90}, "speed_mps": 0.5, "until": {"seconds": 1}}, WAIT], 1: []},
    "B turns 90 deg right at 0.5 m/s for 1 s, then waits until A passes; A walks on": {
        0: [], 1: [{"turn": {"to": "right", "degrees": 90}, "speed_mps": 0.5, "until": {"seconds": 1}}, WAIT]},
    "both stop 3 s, then walk on": {0: [{"speed_mps": 0, "until": {"seconds": 3}}], 1: [{"speed_mps": 0, "until": {"seconds": 3}}]},
    "both stop until the other passes": {0: [WAIT], 1: [WAIT]},
}
for layout, setbacks in layouts.items():
    print(f"## {layout}")
    for name, p in plans.items():
        run, result, c = run_plans(X.MODE_PLAN_ONLY, p, at_s=0.0, name="passage_from_ends_v2",
                                   execution=X.EXECUTION_KEEP_LINE_REPLAN, geometry={"start_setback": setbacks})
        print(f"{name}: resolved={c['resolved']} collision={c['collision']} near_miss={c['near_miss']} "
              f"deadlock={c['deadlock']} first={c.get('who_passed_first')} delay_a={c.get('delay_a_s')} delay_b={c.get('delay_b_s')}")
