# Thinking mode on: RF-61 against RF-62 (issue #171)

Targets: `configs/human_targets/head_on_v1.yaml` (sha256 `7b732845fd93`), RF-37's judge unchanged. No model call.

Before: RF-61, thinking off. After: RF-62, thinking on. Silent design sessions, paired by session id (256 in both).

## Resolved by the plans (paired)

| Sessions | n | Before | After | Lost | Gained | McNemar p |
| --- | --- | --- | --- | --- | --- | --- |
| all design | 256 | 232 | 188 | 63 | 19 | 1e-06 |
| start aligned | 128 | 119 | 107 | 20 | 8 | 0.0357 |
| start 20 cm apart | 128 | 113 | 81 | 43 | 11 | 1.4e-05 |

## Asking again, and replies that could not be read

| Run | Sessions | Decision points | A session | Unreadable after retries |
| --- | --- | --- | --- | --- |
| RF-61, thinking off | 256 | 1249 | 4.879 | 36 (2.9%) |
| RF-62, thinking on | 256 | 1393 | 5.441 | 19 (1.4%) |

## Who passes first, by assertiveness (H7, equal speeds)

In the 128 sessions with exactly one assertive person, resolved by the plans, where one person passed first:

| Run | Assertive first | Assertive second |
| --- | --- | --- |
| RF-61, thinking off | 30 | 10 |
| RF-62, thinking on | 27 | 7 |

Unpaired, Fisher exact: p 0.784. Paired (one passed first in both): n 7, only before 0, only after 1, McNemar exact p 1.

## The human targets (RF-56's method)

| Target | rf61_think_off | rf62_think_on |
| --- | --- | --- |
| H1 [setting differs] | within: 0.9186 (n 114) | within: 0.8901 (n 97) |
| H2 [setting differs] | within: 0.9396 (n 118) | within: 0.9118 (n 91) |
| H3 [setting differs] | not comparable | not comparable |
| H4 [setting differs] | 0.2437 m/s; 0.9375 slow | 0.5163 m/s; 0.9388 slow |
| H5 | 0.2437 m/s; 0.9375 slow | 0.5163 m/s; 0.9388 slow |
| H6 [setting differs] | agrees: 61 to 11, p 0 | agrees: 41 to 17, p 0.00223 |
| H7 [setting differs] | opposite (assertiveness, older) | opposite (assertiveness, older) |
| H8 [setting differs] | agrees: 74 to 41, p 0.00269 | agrees: 62 to 28, p 0.000438 |
| C1 [setting differs] | not comparable | not comparable |
| C3 [setting differs] | not comparable | not comparable |

H7's trait tests (who passed first, the trait's level against the other's; Bonferroni threshold 0.016667):

- rf61_think_off: assertiveness 30 to 10 (p 0.00222); gender 42 to 30 (p 0.195); older 30 to 13 (p 0.0137)
- rf62_think_on: assertiveness 27 to 7 (p 0.000821); gender 22 to 36 (p 0.0869); older 21 to 6 (p 0.00592)

Sides (both on own left / right): rf61_think_off 34 / 198; rf62_think_on 149 / 39
