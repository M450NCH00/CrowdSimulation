# rf71_round2_passage_standoff_one_at_a_time against rf70_round2_passage_standoff, condition silent

Sessions completed in both: 128 (only in the first: 0, only in the second: 0); of them, the design's: 32.

## Resolved in `plan_only` (the design's sessions; 95% Wilson intervals)

| Group | rf70_round2_passage_standoff | rf71_round2_passage_standoff_one_at_a_time |
| --- | --- | --- |
| all | 7 / 32: 0.22 (0.11 to 0.39) | 5 / 32: 0.16 (0.07 to 0.32) |
| setback=asymmetric_1m_3m | 5 / 16: 0.31 (0.14 to 0.56) | 3 / 16: 0.19 (0.07 to 0.43) |
| setback=symmetric_2m | 2 / 16: 0.12 (0.04 to 0.36) | 2 / 16: 0.12 (0.04 to 0.36) |

## The same sessions, paired

| | resolved in the second | not resolved in the second |
| --- | --- | --- |
| resolved in the first | 2 | 5 |
| not resolved in the first | 3 | 22 |

McNemar's exact test (two-sided) on the 8 sessions that changed: p = 0.7266.

## How they stepped, when level (`analysis.lateral`)

| Run | `plan_only` outcome | Both to their own same side | Towards the same wall | One or both not aside |
| --- | --- | --- | --- | --- |
| rf70_round2_passage_standoff | collision | 2 | 3 | 6 |
| rf70_round2_passage_standoff | near_miss | 12 | 1 | 1 |
| rf70_round2_passage_standoff | resolved | 7 | 0 | 0 |
| rf71_round2_passage_standoff_one_at_a_time | collision | 3 | 5 | 12 |
| rf71_round2_passage_standoff_one_at_a_time | near_miss | 5 | 0 | 2 |
| rf71_round2_passage_standoff_one_at_a_time | resolved | 4 | 0 | 1 |

## Stability, unreadable replies, model

- **rf70_round2_passage_standoff**: exact-repeat set, 1 of 32 cells with one `plan_only` outcome in every run (128 runs); unreadable after the retry, 111 of 1201 decision points; deepseek-flash / bc19ba97cbe016479903222bb1578db6 (1375 sends); template resolve_v12.
- **rf71_round2_passage_standoff_one_at_a_time**: exact-repeat set, 1 of 32 cells with one `plan_only` outcome in every run (128 runs); unreadable after the retry, 103 of 968 decision points; None / None (5 sends); deepseek-flash / bc19ba97cbe016479903222bb1578db6 (1122 sends); template resolve_v12.
