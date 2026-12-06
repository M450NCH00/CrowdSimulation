# RF-59: RF-58's kept rules in rule format 4 (issue #166)

**Question.** Can RF-58's five kept rules be written in rule format 4, and when each runs alone in
ORCA, does it do what the agents did, better than plain ORCA?

**What was done.** RF-31's method and config (#108, `docs/rule-translation.md`, sections 13 and 14),
with only the extraction changed (`runs/rf58_round1_head_on`):

1. Each candidate rule is translated once with `translate_v2` (frozen, unchanged), at temperature
   0, and validated with rule generation's categories.
2. **Identity check:** the rule alone in ORCA on the 82 RF-57 sessions it was extracted from,
   against plain ORCA on the same seeds. A session is *reproduced* when the same person passes
   first and both pass on the same sides as in the agents' plans.
3. **Crowd screening:** the two-way flow, 50 + 50 people, with canes, suitcases, phones and
   assertiveness each on half of them, two seeds.

The one code change: the losses table now reads RF-58's speed columns.

**Run.** 2026-11-29 (a Sunday, off-peak): one rule first as a pilot (11:58 UTC), then the other four
(to 12:07 UTC). 5 calls, one each, no retry, **USD 0.0025** (cap 0.05). `deepseek-flash`,
fingerprint `bc19ba97…` on every call. Balance after: USD 4.24.

## Results

All five translations are **valid** (RF-31: 2 of 4). Each was written to
`rule_db_staging/extracted/`, and all are runnable in ORCA.

| Extracted rule | What the format 4 rule does | Matched | Reproduced (plain ORCA 0.24) | Same sides | Resolved (plain ORCA 0.00) | Crowd collisions (baseline 86, 68) |
| --- | --- | --- | --- | --- | --- | --- |
| `01d05eb8ef`: slow a little for someone with a cane, suitcase or phone | when **either** has one, **both** sidestep 0.4 m right and slow to 0.9 | 72 of 82 | **0.54** | 0.83 | **0.68** | 105, 92 |
| `19da31c867`: the slower person slows first | the slower slows to 1.0 m/s from 9.8 m; the faster keeps speed | 42 | 0.24 | 0.37 | 0.00 | 351, 590 |
| `3b2cdb1393`: extra room for someone with a cane, suitcase or phone | the other person sidesteps 0.5 m right from 9.8 m and lets them go first | 72 | 0.41 | 0.83 | 0.00 | 678, 395 |
| `47a47cc01b`: move further right when the other drifted left | **both sidestep 0.45 m right in every head-on** (the condition was lost) | 82 | **0.56** | 0.84 | **1.00** | **83, 94** |
| `ad20449a9c`: nobody stops or backs up first | both turn 30° **left** in every head-on | 82 | 0.06 | 0.15 | 1.00 | 177, 169 |

"Resolved" is `plan_only`'s sense: no collision or near miss. Plain ORCA never resolves a head-on in
that sense; the two pass within the near-miss distance.

## Findings

1. **A right-hand sidestep for both people does what the agents did.** Rule `47a47cc01b` lost its
   condition in translation and became "in every head-on, both step 0.45 m to their own right". It
   resolves all 82 sessions and reproduces 0.56 of them, against plain ORCA's 0.24 (who goes first is
   the same as plain ORCA's, 0.65; the sides go from 0.37 to 0.84). In the crowd it gives as many
   collisions as the baseline (83 and 94, against 86 and 68) with higher throughput. RF-31's best rule
   (both turn 10° left) also resolved all its sessions, but reproduced fewer than plain ORCA (0.20
   against 0.36): it sent the pairs left, where the agents mostly passed right.

2. **The fragile-person rule works, but not as extracted.** `01d05eb8ef` (the one RF-58 rule that beat
   its baseline) became a rule for both people: when either has a cane, a suitcase or a phone, both
   sidestep right and slow to 0.9. It reproduces 0.54 and resolves 0.68. The translator turned "this
   person slows for the other" into "both", probably because its condition reads the cane through
   `either.`, and roles by a condition would have been needed to keep "the other". Most of
   its gain is probably the shared right-hand sidestep of finding 1. *My reading, not tested here:* a
   test that switches off the slow-down would separate the two.

3. **Rules that give way by role make the crowd worse.** In the crowd, rules `19da31c867` (the slower
   slows) and `3b2cdb1393` (the other gives room and follows) give **4 to 9 times the baseline's
   collisions**. They pass crowd screening only because screening checks for gridlock. Neither
   resolves a single head-on session.

4. **The translator invented an action.** `ad20449a9c` says only that nobody stops or backs up.
   Format 4 needs an action, and the translator wrote "both turn 30° left". The pair always clears
   (resolved 1.00), but on the wrong side: 0.15 of sides match, against plain ORCA's 0.37. The
   translator listed it only as an approximation of the rule's words. The mechanical check has no
   category for an action that was added rather than lost.

5. **What was lost.**
   - Every rule lost the condition (silent, non-verbal or talk), which format 4 does not read.
   - Three lost the layout, and one the number of decisions.
   - The speed columns were readable: the slower-person rule gives roles by ordering `agent.speed_mps`
     with a 0.05 m/s tie.

## What it means

- **A candidate for the human-target check:** "in a head-on meeting, both step about 0.45 m to their
  own right". It is the simplest rule, it does what the agents did better than plain ORCA, and it is
  harmless in a crowd. The fragile-person version adds a slow-down whose own effect is not yet known.
  The next issue checks both against RF-37's human targets and promotion table.
- **Rules that assign a role (who gives way) do badly in a crowd.** In the crowd each person meets
  many others, and the roles change from one meeting to the next.
- **The translator can add as well as lose.** A check of each translated directive against the
  extracted rule's action would catch this. It would be a change to the method, for the user to
  decide.

## Decisions and assumptions

- *The user's:* the cap (USD 0.05); RF-31's method unchanged.
- *Mine:*
  - the speed columns' mapping in the losses table (new keys only; RF-12's and RF-31's recorded
    losses are unchanged, which a test checks).
  - the screening runs' interaction logs are left out of git, as RF-31's are (`.gitignore`). Each
    run's `config.json`, `outcome.json` and `events.jsonl` are kept.
- *Limits:*
  - one translation per rule, at temperature 0.
  - the identity check measures who passed first and the sides, against the agents' plans. That is
    not the same as human behaviour, which is the next issue's question.
  - two crowd seeds.
