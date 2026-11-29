# Who passes first with a speed gap: RF-57 run 2 (issue #161)

Targets: `configs/human_targets/head_on_v1.yaml` (sha256 `7b732845fd93`), RF-37's judge unchanged. No model call.

RF-57 run 2, `resolve_factors_v3`, 1.48 against 1.10 m/s: 256 silent design sessions, 223 resolved by the plans alone.

## The faster walker passes first

In head-on, the first out of the conflict zone passed first, so the faster walker leads by kinematics alone. Plain ORCA (no plan, the same seed) is the mechanical baseline.

| Mode | Faster first | Slower first | Together or no one | p |
| --- | --- | --- | --- | --- |
| plan_only (resolved) | 173 | 4 | 46 | < 1e-6 |
| plain ORCA (all) | 256 | 0 | 0 | < 1e-6 |

## Speed against assertiveness

Sessions with exactly one assertive person, by which walker that person is. For the slower, assertive person to pass first, the faster, agreeable one must give way.

| Assertive person is | Sessions | Resolved | Together | Assertive first | Other first |
| --- | --- | --- | --- | --- | --- |
| the faster walker | 64 | 56 | 12 | 44 | 0 |
| the slower walker | 64 | 57 | 13 | 2 | 42 |

Fisher exact on the two rows: p < 1e-6. Without exactly one assertive person (resolved, one first): faster first 87, slower first 2.

## H7, with the faster walker known

- Verdict of record (`not_predicted_by_traits`): **agrees**; assertiveness 46 to 42 (p 0.749); gender 90 to 87 (p 0.881); older 46 to 39 (p 0.515)
- With the faster walker held fixed (`not_predicted_by_traits_given`, not the verdict of record): **agrees**

## Resolved, paired with run 1

| n | Run 1 | Run 2 | Lost | Gained | p |
| --- | --- | --- | --- | --- | --- |
| 256 | 228 | 223 | 31 | 26 | 0.597 |

## The human targets (RF-56's method)

| Target | rf57_v3 | rf57_speeds |
| --- | --- | --- |
| H1 [setting differs] | within: 0.9441 (n 117) | within: 0.9307 (n 111) |
| H2 [setting differs] | within: 0.9274 (n 111) | within: 0.952 (n 112) |
| H3 [setting differs] | not comparable | not comparable |
| H4 [setting differs] | 0.2614 m/s; 0.9474 slow | 0.253 m/s; 0.9462 slow |
| H5 | 0.2614 m/s; 0.9474 slow | 0.253 m/s; 0.9462 slow |
| H6 [setting differs] | agrees: 53 to 20, p 0.000142 | not shown: 97 to 79, p 0.2 |
| H7 [setting differs] | opposite (gender) | agrees |
| H8 [setting differs] | agrees: 79 to 32, p 9e-06 | agrees: 72 to 39, p 0.00224 |
| C1 [setting differs] | not comparable | not comparable |
| C3 [setting differs] | not comparable | not comparable |
