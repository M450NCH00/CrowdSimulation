# RF-64: RF-63's kept rules in rule format 4, identity check and crowd screening (issue #176)

**Question.** Can RF-63's kept rules, keep left above all, be run in ORCA, and do they reproduce what
RF-62's agents (thinking on) did? RF-59's method (RF-31's `translate_v2`,
`docs/rule-translation.md`, sections 13 and 14) with only the source changed
(`configs/translation/rf64_round1_head_on_thinking.yaml`).

**Run.** 2026-12-07, off-peak, `deepseek-flash`, thinking off, temperature 0. Pilot (keep left,
`--limit 1`) 05:29:32 to 05:32:35 UTC, then the other two to 05:39:24 UTC. 3 calls, one each, no retry,
**USD 0.0011** (cap 0.05). Balance after: **USD 0.99** (1.00 before).

The identity check replays each rule alone in ORCA on the 34 RF-62 sessions RF-63 showed the
extractor (seeds 30101 and 30102), against plain ORCA on the same seeds. "Reproduced" means both who
passed first and both passing sides match the agents' plans in `plan_only`. "Resolved" is `plan_only`'s
sense: no collision or near miss. Crowd screening runs each rule alone in the two-way flow (100 people,
2 seeds), as RF-59.

| Extracted rule | What the format 4 rule does | Matched | Reproduced (plain ORCA 0.18) | Same sides | Resolved (plain ORCA 0.00) | Crowd collisions (baseline 86, 68) |
| --- | --- | --- | --- | --- | --- | --- |
| `4fbf705e5f`: keep to your own left | in a head-on in a passage up to 1.8 m wide, **both prefer the left and sidestep 0.4 m left from 9.8 m** | 34 of 34 | **0.56** | 0.76 | **1.00** | 86, 68 (never fired) |
| `ae7801a1cf`: slow for someone with a cane, suitcase or phone | **everyone** within 9.8 m slows to 0.9 m/s, unless urgent or holding their ground (the cue was lost) | 34 | 0.18 | 0.26 | 0.00 | **1,435, 1,826; gridlock on both seeds** |
| `b0351cd81f`: with a suitcase or cane, do not stop | when either has a suitcase or a cane, both sidestep 0.5 m **left** at 1.0 m/s | 27 | 0.44 (0.52 of matched) | 0.62 | 0.79 | 426, 447 |

All three are valid and runnable. Rule files: `rule_db_staging/extracted/rules/<id>.v1.yaml`. The
references are copied from the extraction, unchecked.

## Findings

1. **Keep left translates faithfully and resolves every session.** Both people step 0.4 m to their own
   left from 9.8 m, the distance of the agents' first decision. In ORCA it resolves all 34 sessions,
   against none for plain ORCA, and reproduces 0.56 of what the agents did. That is RF-59's right-hand
   sidestep mirrored, and with the same scores (0.56 reproduced, 1.00 resolved, on RF-57's 82 sessions).
   - The agents with thinking on failed 19 of RF-62's 64 design sessions, most of them by dancing
     (RF-63's dance check). The rule cannot dance: both commit to the left once and do not re-plan.
   - It reproduces only 0.56 because the agents themselves did not all go left (first plans left in 70
     of 90 rows), and who passed first often differs (the rule passes "together").
   - What the translator dropped: "when the other is seen to move right or slow, the keeper shifts right
     instead", the condition (silent), equal speeds, and the range of the sidestep (0.15 to 0.6 m).

2. **The crowd screen did not test keep left.** Its condition is a passage at most 1.8 m wide, and the
   two-way flow is wider, so it never fired: its crowd numbers are the baseline's. Whether keep left
   helps or harms in a crowd is still open; RF-60's realistic scenarios would test it.

3. **The fragile-person rule lost its cue in translation and harms.** The translator left out "the other
   is elderly, uses a cane, pulls a large suitcase or is on their phone", although rule format 4 can read
   these (RF-59's version did). What is left slows everyone, and gridlocks the crowd on both seeds (95
   and 78 of 100 arrived) with 17 to 27 times the baseline's collisions. The extraction showed the cue is
   real (slows in 39 of 40 rows with it); this is a translation failure, at temperature 0 with one call.

4. **The no-stop rule gained a sidestep to the left.** "Slow and shift but keep moving" became "both step
   0.5 m left when either has a suitcase or a cane": keep left again, with a narrower trigger. It
   reproduces 0.52 of the sessions it matches, but makes 5 to 7 times the baseline's crowd collisions,
   and passes screening only because screening checks for gridlock (RF-59's open question).

## What it means

- **Keep left is now a runnable rule**, ready for RF-60's checks: harm in the realistic scenarios
  (RF-18), the human targets (RF-37) and the promotion table. RF-59's right-hand sidestep stayed staged
  there, on H3: it started about 6.2 m out at every speed. Keep left starts at 9.8 m, so H3 is likely to
  count against it too, unless its start is tied to the time to meet.
- **The other two rules should not go on** as translated: one lost its cue, the other became a variant of
  keep left.

## Decisions and assumptions

- *The user's:* the cap (USD 0.05) and running off-peak before 06:00 UTC (2026-12-07).
- *Mine:* RF-59's config unchanged apart from the source, the name and the cap; RF-63's three candidates
  only (no unstable rule); a mock probe that forced the mock's valid path, so the identity check and the
  screen ran on RF-62's sessions before the paid run (the hash-chosen paths gave no valid rule).
- *Limits:* one translation per rule (temperature 0); 34 sessions; two crowd seeds; screening checks
  gridlock only.
