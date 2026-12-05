# Full detail out to 10 m: RF-57 run 1 against RF-61 (issue #169)

Targets: `configs/human_targets/head_on_v1.yaml` (sha256 `7b732845fd93`), RF-37's judge unchanged. No model call.

Before: RF-57 run 1, `llm_view_v1` (one short line from 5 to 10 m). After: RF-61, `llm_view_v2` (full detail out to 10 m). Silent design sessions, paired by session id (256 in both).

## Resolved by the plans (paired)

| Sessions | n | Before | After | Lost | Gained | McNemar p |
| --- | --- | --- | --- | --- | --- | --- |
| all design | 256 | 228 | 232 | 22 | 26 | 0.665 |
| start aligned | 128 | 118 | 119 | 9 | 10 | 1 |
| start 20 cm apart | 128 | 110 | 113 | 13 | 16 | 0.711 |

## Asking again, and replies that could not be read

| Run | Sessions | Decision points | A session | Unreadable after retries |
| --- | --- | --- | --- | --- |
| RF-57 run 1, `llm_view_v1` (one short line from 5 to 10 m) | 256 | 1282 | 5.008 | 44 (3.4%) |
| RF-61, `llm_view_v2` (full detail out to 10 m) | 256 | 1249 | 4.879 | 36 (2.9%) |

## Who passes first, by assertiveness (H7, equal speeds)

In the 128 sessions with exactly one assertive person, resolved by the plans, where one person passed first:

| Run | Assertive first | Assertive second |
| --- | --- | --- |
| RF-57 run 1, `llm_view_v1` (one short line from 5 to 10 m) | 28 | 14 |
| RF-61, `llm_view_v2` (full detail out to 10 m) | 30 | 10 |

Unpaired, Fisher exact: p 0.471. Paired (one passed first in both): n 11, only before 2, only after 3, McNemar exact p 1.

## The human targets (RF-56's method)

| Target | rf57_v1view | rf61_v2view |
| --- | --- | --- |
| H1 [setting differs] | within: 0.9441 (n 117) | within: 0.9186 (n 114) |
| H2 [setting differs] | within: 0.9274 (n 111) | within: 0.9396 (n 118) |
| H3 [setting differs] | not comparable | not comparable |
| H4 [setting differs] | 0.2614 m/s; 0.9474 slow | 0.2437 m/s; 0.9375 slow |
| H5 | 0.2614 m/s; 0.9474 slow | 0.2437 m/s; 0.9375 slow |
| H6 [setting differs] | agrees: 53 to 20, p 0.000142 | agrees: 61 to 11, p 0 |
| H7 [setting differs] | opposite (gender) | opposite (assertiveness, older) |
| H8 [setting differs] | agrees: 79 to 32, p 9e-06 | agrees: 74 to 41, p 0.00269 |
| C1 [setting differs] | not comparable | not comparable |
| C3 [setting differs] | not comparable | not comparable |

H7's trait tests (who passed first, the trait's level against the other's; Bonferroni threshold 0.016667):

- rf57_v1view: assertiveness 28 to 14 (p 0.0436); gender 48 to 26 (p 0.0141); older 21 to 16 (p 0.511)
- rf61_v2view: assertiveness 30 to 10 (p 0.00222); gender 42 to 30 (p 0.195); older 30 to 13 (p 0.0137)

Sides (both on own left / right): rf57_v1view 41 / 187; rf61_v2view 34 / 198
