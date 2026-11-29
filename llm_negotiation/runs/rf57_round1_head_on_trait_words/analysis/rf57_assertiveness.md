# Who passes first, by assertiveness: RF-55 against RF-57 (issue #161)

Targets: `configs/human_targets/head_on_v1.yaml` (sha256 `7b732845fd93`), RF-37's judge unchanged. No model call.

Before: RF-55, `resolve_factors_v2` ("tend to hold your ground"). After: RF-57, `resolve_factors_v3` ("confident and assertive"). Silent design sessions, paired by session id (256 in both;
128 with exactly one person who holds their ground).

## The assertive person passes first

In sessions with exactly one assertive person, resolved by the plans, where one person passed first:

| Run | Assertive first | Assertive second |
| --- | --- | --- |
| RF-55, `resolve_factors_v2` ("tend to hold your ground") | 37 | 5 |
| RF-57, `resolve_factors_v3` ("confident and assertive") | 28 | 14 |

Unpaired, Fisher exact (added after the run): p 0.0352. Resolved passes in these sessions with one person first / together: rf55_v2 42 / 56; rf57_v3 42 / 75.

Paired (resolved in both, one passed first in both): n 10; assertive first 9 before, 8 after;
first only before 1, only after 0; McNemar exact p 1.

## Resolved by the plans (paired)

| Sessions | n | Before | After | Lost | Gained | p |
| --- | --- | --- | --- | --- | --- | --- |
| all design | 256 | 206 | 228 | 21 | 43 | 0.00815 |
| one assertive | 128 | 98 | 117 | 8 | 27 | 0.00188 |

## The human targets (RF-56's method)

| Target | rf55_v2 | rf57_v3 |
| --- | --- | --- |
| H1 [setting differs] | within: 0.9334 (n 102) | within: 0.9441 (n 117) |
| H2 [setting differs] | within: 0.8938 (n 104) | within: 0.9274 (n 111) |
| H3 [setting differs] | not comparable | not comparable |
| H4 [setting differs] | 0.2608 m/s; 0.9248 slow | 0.2614 m/s; 0.9474 slow |
| H5 | 0.2608 m/s; 0.9248 slow | 0.2614 m/s; 0.9474 slow |
| H6 [setting differs] | agrees: 70 to 14, p 0 | agrees: 53 to 20, p 0.000142 |
| H7 [setting differs] | opposite (assertiveness) | opposite (gender) |
| H8 [setting differs] | agrees: 70 to 32, p 0.000213 | agrees: 79 to 32, p 9e-06 |
| C1 [setting differs] | not comparable | not comparable |
| C3 [setting differs] | not comparable | not comparable |

H7's trait tests (who passed first, the trait's level against the other's; Bonferroni threshold 0.016667):

- rf55_v2: assertiveness 37 to 5 (p 0); gender 51 to 34 (p 0.0821); older 30 to 18 (p 0.111)
- rf57_v3: assertiveness 28 to 14 (p 0.0436); gender 48 to 26 (p 0.0141); older 21 to 16 (p 0.511)

Sides (both on own left / right): rf55_v2 62 / 144; rf57_v3 41 / 187
