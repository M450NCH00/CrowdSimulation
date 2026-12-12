# Resolution: rf69_round2_passage_thinking

Status completed: 128 of 128 session(s) have a record.

## Physical resolution, per encounter type and condition

Resolved as the scenario defines it (the passing scenarios: both left the conflict zone with no collision, no near miss and no deadlock, within the time limit), in each mode's replay. `by LLM` is the Step 1 answer: resolved in `plan_only` and not handed to ORCA. `plain ORCA` is the case's own run with no plan, on the same seed; the cases were chosen as severe conflicts, so plain ORCA often passes within the near-miss distance.

| Encounter type | Scenario | Condition | Sessions | With an encounter | plan_only | plan_orca | by LLM | plain ORCA | Not resolved by LLM | Mean decision points | Mean calls | Cap reached |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| single_file_segment | passing | silent | 128 | 128 | 12% | 12% | 12% | 0% | 101 | 10.445 | 12.836 | 0 |

## How encounters ended

- collision: 53
- deadlock: 48
- passed: 27

## Debriefs

- common_sense: 240
- habit: 7
- local_custom: 3
- none: 6

## Tokens and cost

Preview (worst case) USD 576.7289856; actual USD 3.975110202 (aborted sessions USD 0.0); cap USD 6.0. At most 0.0646 of a session's preview was used.

## Failure modes

- outcome_completed: 128
- retried_decision_points: 50
- unreadable_decision_point:empty_output: 1
- unreadable_decision_point:not_json: 17
- unreadable_decision_point:sidestep_standing_still: 5
- unreadable_decision_point:unknown_until: 2
