# RF-20: round 2's kept rules in rule format 4, identity check and crowd screening (issue #76)

**Question.** Can RF-20's four kept rules, extracted from RF-68's 33 resolved passage sessions, be run
in ORCA, and do they reproduce what RF-68's agents did? RF-59's and RF-64's method (RF-31's
`translate_v2`, `docs/rule-translation.md`, sections 13 and 14), with only the source changed
(`configs/translation/rf20_round2_passage.yaml`).

**Run.** 2026-12-10, off-peak, `deepseek-flash`, thinking off, temperature 0. Pilot (keep right,
`--limit 1`): call at 04:04:31 UTC, checks finished 04:07:24 UTC. Then the other three, calls at
04:07:43 to 04:07:53 UTC, checks finished 04:11:40 UTC. 4 calls, one each, no retry,
**USD 0.0018** (cap 0.05). Balance after: **USD 8.69** (8.69 before; the endpoint shows two decimals).

The identity check replays each rule alone in ORCA on the 24 RF-68 sessions of RF-20's main table, the
sessions the extractor saw (seed 68201), against plain ORCA on the same seed. "Reproduced" means both
who passed first and both passing sides match the agents' plans in `plan_only`. "Resolved" is
`plan_only`'s sense: no collision or near miss. Crowd screening runs each rule alone in the two-way
flow (100 people, 2 seeds), as RF-59 and RF-64 did.

| Extracted rule | What the format 4 rule does | Matched | Reproduced (plain ORCA 0.04) | Same sides (plain 0.13) | Resolved (plain ORCA 0.00) | Crowd collisions (baseline 86, 68) |
| --- | --- | --- | --- | --- | --- | --- |
| `00c3ff905c`: keep to your own right | in a passage under 1.0 m wide, **both prefer the right and sidestep 0.35 m right from 8.0 m** until the other passes | 24 of 24 | **0.67** | 0.83 | **0.00** | 86, 68 (never fired) |
| `645ea73d35`: extra clearance for someone slower, older, or with a cane, suitcase or phone | in a passage under 1.0 m wide, the one who is 70 or over, or has a cane, a suitcase or a phone, **goes first**; the other goes second, sidesteps 0.4 m right from 2.0 m and slows to 0.6 m/s | 22 of 24 | **0.67** (0.73 of matched) | 0.79 | **0.92** (1.00 of matched) | 86, 68 (never fired) |
| `9bbc4b7bd9`: no stop or backing up on the first plan; slow and sidestep | in a passage under 1.0 m wide, both walk at 0.9 of their speed and slow to 1.0 m/s from 3.0 m to 0.5 m (**the sidestep was lost**) | 24 of 24 | 0.38 | 0.50 | 0.00 | 86, 68 (never fired) |
| `a47cdbdbf9`: no signal or talk in the silent condition | not expressible: it is about communication, which rule format 4 does not act on | | not run | | | not run |

Three are valid and runnable. One is not expressible. Rule files:
`rule_db_staging/extracted/rules/<id>.v1.yaml`, and `.v2.yaml` with the screening results. The
references are copied from the extraction, unchecked (RF-14).

## Findings

1. **Only the extra-clearance rule resolves the passage.** When the older or aided person goes first
   and the other steps aside and slows, ORCA resolves 22 of the 24 sessions: all 22 the rule matched.
   Plain ORCA resolves none. The rule also reproduces 0.67 of what the agents did (0.73 of the
   sessions it matched).
   - In two sessions neither person is 70 or over or aided, so the rule does not fire (`tie: no_match`).
   - What the translator dropped or approximated:
     - "clearly slower" (format 4 has no other-speed comparison in this role test);
     - the exception that an urgent giver who holds their ground keeps right without slowing;
     - the sessions where the older or cane user moved aside instead (the roles reversed).
   - This is the rule RF-20's extraction found to beat its baseline held out (0.67 against 0.50).
   - The order it sets (assisted first) is close to the unstable "who passes first" rule (1 of 3 runs,
     0.83 held out), which was not kept.

2. **Keep right reproduces the agents' sides but does not resolve the passage.** Both people step
   0.35 m to their own right from 8.0 m, as the agents' first plans did. In a passage under 1.0 m wide
   that is not enough room for two people side by side, so ORCA resolves none of the 24 sessions.
   - It reproduces 0.67 of what the agents did: same first and same sides, but still a near miss or
     a collision.
   - This matches RF-68's finding: 236 of 256 first plans moved aside (median 0.35 m) and kept moving,
     and only 7 of 32 first runs resolved. In the passage, keeping right alone does not settle who
     goes first. The extractor wrote this too ("keeping right alone does not resolve"), and the
     translator listed it as dropped.
   - Contrast round 1: in the 1.8 m corridor, the same move (RF-59's keep right, RF-64's keep left)
     resolved every session.

3. **The "no first stop" rule lost its sidestep and resolves nothing.** The translator kept the
   slowing (0.9 of speed, then 1.0 m/s between 3.0 m and 0.5 m) and listed the sidestep as left out.
   That is a rule about speed only, and in ORCA it resolves none of the 24 sessions and reproduces
   0.38. As a finding it only restates RF-68's first-plan analysis (no one stopped on a first plan).

4. **The "no signal" rule is not expressible**, as expected: it only restates the silent condition.

5. **The crowd screen did not test any of the rules.** All three fire only in a passage under 1.0 m
   wide, and the two-way flow is a wider corridor. So no rule fired on either seed and every number
   equals the baseline (collisions 86 and 68, no gridlock). The verdict "passed" therefore says only
   that the rules do no harm where they do not apply. RF-64's keep left had the same limitation.
   A crowd at a narrow passage would be needed to screen round 2's rules. That is RF-20's task 5
   (the RF-18 rerun with round 1's and round 2's rules) or a new crowd scenario, which needs the
   user's decision.

## What this means for round 2

Of round 2's four kept rules, one gives the passage a working resolution in a simulator: the person who
is older or aided goes first, and the other steps aside and slows. It is also the only one that beat its
held-out baseline. Keep right, the dominant behaviour, reproduces the agents but leaves the passage
unresolved, as the agents themselves mostly did. The remaining two restate the experiment's set-up
(silent) or a first-plan observation.

These are candidates. Whether people give way to older or aided pedestrians at a narrow passage is for
RF-14's check against published studies (RF-20's task 4).
