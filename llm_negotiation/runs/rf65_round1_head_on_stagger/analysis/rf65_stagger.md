# Re-asks one at a time: RF-62 against RF-65 (issue #178)

Targets: `configs/human_targets/head_on_v1.yaml` (sha256 `7b732845fd93`), RF-37's judge unchanged. No model call.

Before: RF-62, re-asked together. After: RF-65, re-asked one at a time. Silent design sessions, paired by session id (256 in both).

## Resolved by the plans (paired)

| Sessions | n | Before | After | Lost | Gained | McNemar p |
| --- | --- | --- | --- | --- | --- | --- |
| all design | 256 | 188 | 223 | 21 | 56 | 8.2e-05 |
| start aligned | 128 | 107 | 119 | 7 | 19 | 0.029 |
| start 20 cm apart | 128 | 81 | 104 | 14 | 37 | 0.00177 |

## Asking again, and replies that could not be read

| Run | Sessions | Decision points | A session | Unreadable after retries |
| --- | --- | --- | --- | --- |
| RF-62, re-asked together | 256 | 1393 | 5.441 | 19 (1.4%) |
| RF-65, re-asked one at a time | 256 | 1021 | 3.988 | 9 (0.9%) |

## Who passes first, by assertiveness (H7, equal speeds)

In the 128 sessions with exactly one assertive person, resolved by the plans, where one person passed first:

| Run | Assertive first | Assertive second |
| --- | --- | --- |
| RF-62, re-asked together | 27 | 7 |
| RF-65, re-asked one at a time | 42 | 10 |

Unpaired, Fisher exact: p 1. Paired (one passed first in both): n 15, only before 2, only after 3, McNemar exact p 1.

## The human targets (RF-56's method)

| Target | rf62_together | rf65_one_at_a_time |
| --- | --- | --- |
| H1 [setting differs] | within: 0.8901 (n 97) | within: 0.8877 (n 112) |
| H2 [setting differs] | within: 0.9118 (n 91) | within: 0.8611 (n 111) |
| H3 [setting differs] | not comparable | not comparable |
| H4 [setting differs] | 0.5163 m/s; 0.9388 slow | 0.4817 m/s; 0.9148 slow |
| H5 | 0.5163 m/s; 0.9388 slow | 0.4817 m/s; 0.9148 slow |
| H6 [setting differs] | agrees: 41 to 17, p 0.00223 | agrees: 63 to 14, p 0 |
| H7 [setting differs] | opposite (assertiveness, older) | opposite (assertiveness, older) |
| H8 [setting differs] | agrees: 62 to 28, p 0.000438 | agrees: 77 to 34, p 5.5e-05 |
| C1 [setting differs] | not comparable | not comparable |
| C3 [setting differs] | not comparable | not comparable |

H7's trait tests (who passed first, the trait's level against the other's; Bonferroni threshold 0.016667):

- rf62_together: assertiveness 27 to 7 (p 0.000821); gender 22 to 36 (p 0.0869); older 21 to 6 (p 0.00592)
- rf65_one_at_a_time: assertiveness 42 to 10 (p 9e-06); gender 38 to 39 (p 1); older 35 to 7 (p 1.5e-05)

Sides (both on own left / right): rf62_together 149 / 39; rf65_one_at_a_time 172 / 51
