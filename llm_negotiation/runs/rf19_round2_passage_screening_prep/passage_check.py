"""Issue #75 (RF-19): can scripted plans resolve the passage meeting in plan_only, under keep_line_replan?

The mock's scripted replies never pair backing up with waiting, so the mock rehearsal cannot show that the
passage is solvable. This runs a few hand-written plan pairs through the executor, with the test suite's
run_plans helper (tests/test_execute.py), on passage_meet_middle_v1's default layout (each walked 1.7 m in, plans
given at 0 s). No model call. From llm_negotiation/:

    PYTHONPATH=. python runs/rf19_round2_passage_screening_prep/passage_check.py > runs/rf19_round2_passage_screening_prep/passage_check.txt
"""
import math, sys
sys.path.insert(0, "tests")
from test_execute import run_plans, X
plans = {
    "A backs out of the stretch then waits; B waits 4 s then walks": {
        0: [{"back_up_m": 3.0, "until": "i_am_out_of_the_stretch"}, {"speed_mps": 0, "until": "other_passes"}],
        1: [{"speed_mps": 0, "until": {"seconds": 4}}, {"speed_mps": 1.3, "until": {"seconds": 6}}]},
    "A backs out then waits; B carries on at once": {
        0: [{"back_up_m": 3.0, "until": "i_am_out_of_the_stretch"}, {"speed_mps": 0, "until": "other_passes"}],
        1: []},
    "A backs out, steps 0.6 m right, waits; B waits 4 s then walks": {
        0: [{"back_up_m": 3.0, "until": "i_am_out_of_the_stretch"}, {"back_up_m": 0.6}, {"sidestep": {"to": "right", "metres": 0.6}, "speed_mps": 0.6, "until": {"seconds": 2}}, {"speed_mps": 0, "until": "other_passes"}],
        1: [{"speed_mps": 0, "until": {"seconds": 5}}, {"speed_mps": 1.3, "until": {"seconds": 8}}]},
    "A backs out 2.5 m more than the stretch, steps right, waits; B waits 6 s": {
        0: [{"back_up_m": 4.0}, {"sidestep": {"to": "right", "metres": 0.6}, "speed_mps": 0.6, "until": {"seconds": 2}}, {"speed_mps": 0, "until": "other_passes"}],
        1: [{"speed_mps": 0, "until": {"seconds": 6}}, {"speed_mps": 1.3, "until": {"seconds": 8}}]},
    "both wait 3 s": {0: [{"speed_mps": 0, "until": {"seconds": 3}}], 1: [{"speed_mps": 0, "until": {"seconds": 3}}]},
}
for name, p in plans.items():
    run, result, c = run_plans(X.MODE_PLAN_ONLY, p, at_s=0.0, name="passage_meet_middle_v1", execution=X.EXECUTION_KEEP_LINE_REPLAN if hasattr(X, "EXECUTION_KEEP_LINE_REPLAN") else X.EXECUTION_RF4)
    print(f"{name}: resolved={c['resolved']} collision={c['collision']} near_miss={c['near_miss']} deadlock={c['deadlock']} first={c.get('who_passed_first')} backed_a={c.get('backed_distance_a_m')}")
