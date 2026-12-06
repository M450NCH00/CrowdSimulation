# Rule extraction: rf58_round1_head_on

RF-58, round 1 (head-on) on the current set-up: the rules behind how LLM agents resolved head-on meetings in a corridor, at equal speeds and with a speed gap, extracted three times from RF-57's pooled design sessions, each with references, debrief support and a held-out fidelity score.

Status: completed; client deepseek; cost USD 0.017904 (worst case USD 0.146594, cap USD 0.10).

## head_on

Gate: 110 of 128 design sessions resolved in `plan_only`, 0.86 (95% CI 0.79 to 0.91); threshold 0.5: **passes**.

Main table 82 sessions (164 rows); held out 28 sessions (56 rows); failed sessions shown 18. Coin-flip cells: 75 of 128 repeated.

| Run | Outcome | Rules | Categories | Cost (USD) |
| --- | --- | --- | --- | --- |
| 1 | completed | 5 | {'schema_error': 2, 'valid': 3} | 0.001662 |
| 2 | completed | 10 | {'valid': 8, 'schema_error': 1, 'needs_communication': 1} | 0.004321 |
| 3 | completed | 6 | {'valid': 4, 'schema_error': 2} | 0.003996 |

Across the runs: {'schema_error': 5, 'valid': 15, 'needs_communication': 1} (a `protected_attribute` rule is counted, never stored).

| Rule | Status | Found in | Target | Held-out accuracy | References |
| --- | --- | --- | --- | --- | --- |
| The person who is slower (speed_vs_other slower) is the one who slows down or sidesteps in the first plan; the faster person keeps speed and does not slow first. | candidate | 2/3 | `first_slowed` | 22/56 (0.39) against 0.43 for always `no` | no known source |
| When the other person is seen as elderly, or using a cane, or pulling a large suitcase, or looking at a phone (other_mobility_aid cane, other_load large_suitcase, other_distraction phone), the person gives extra room: a larger sidestep (0.35–0.5 m) and often a slight slow, and lets that person pass. | candidate | 3/3 | `first_side` | 37/56 (0.66) against 0.66 for always `right` | no known source |
| Nobody stops or backs up in these sessions; every first plan is either a sidestep, a turn, or carrying on unchanged, and measured stopped and backed_up stay "no". | unstable | 1/3 | `stopped` | 56/56 (1.00) against 1.00 for always `no` | no known source |
| When the other has already drifted to this person's left, the person moves further to their own right to hold the gap on that side. | candidate | 2/3 | `first_side` | 37/56 (0.66) against 0.66 for always `right` | no known source |
| When the other is seen as having a cane or suitcase, or looking at a phone, this person starts a modest slow-down of about 0.1 m/s while easing aside early, rather than stopping. | candidate | 2/3 | `first_slowed` | 40/56 (0.71) against 0.43 for always `no` | no known source |
| When the person is faster than the other, they only slow if the other is fragile (cane, suitcase or phone); otherwise they hold speed. | unstable | 1/3 | `first_slowed` | 27/56 (0.48) against 0.43 for always `no` | no known source |
| Nobody stops or backs up first when resolving; the first plan is always a turn or a speed change, never a full stop or a reverse. | candidate | 2/3 | `first_stopped` | 56/56 (1.00) against 1.00 for always `no` | no known source |
| When both walkers are still at 1.30 m/s and the lines are only 20 cm apart, the pair still pass with passing_side right on both sides, but when they are aligned they often share the same side and bump. | unstable | 1/3 | `passing_side` | 46/56 (0.82) against 0.82 for always `right` | no known source |
| When the other is given a cane or a large suitcase, the person on the right passes first more often than not, letting the slower or laden walker arrive second. | unstable | 1/3 | `passed_first` | 18/56 (0.32) against 0.43 for always `together` | no known source |
| In the silent condition nobody signals or speaks; in non_verbal some signal; in talk most speak. (needs communication) | unstable | 1/3 | `signalled` | 56/56 (1.00) against 1.00 for always `n/a` | no known source |

Fidelity says whether a rule describes the LLM agents' behaviour, not whether it describes people (RF-14). References and debrief sources are unchecked.
