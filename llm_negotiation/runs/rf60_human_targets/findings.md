# RF-60: RF-59's two rules under the promotion table (issue #168)

Runs of 2026-11-29 and 2026-11-30, no model call, USD 0. The machine-written tables are `report.md` (human
targets), `../rf60_cane_human_targets/report.md` (pairs with one cane user) and the three rule-set
evaluations' own `report.md` (RF-18's measure): `../rf60_round1_realistic/`, `../rf60_head_on/`,
`../rf60_flow_density/`. The evidence grades are in
`../../../literature/rule-verification/evidence/rf60_rf59_rules.md`.

## What was run

- **The rules** (RF-59, rule format 4, version 2):
  - `ext_head_on_47a47cc01b`, the **sidestep rule**: in every head-on, both step 0.45 m to their own right;
  - `ext_head_on_01d05eb8ef`, the **fragile-person rule**: when either has a cane, a large suitcase or a phone,
    both step 0.4 m right and slow to 0.9.
- **The arms**, against plain ORCA: each rule alone, both together (the fragile-person rule at priority 600,
  so the narrower rule wins where both match, the user's choice for RF-38 applied again), and the reference
  default set.
- **Harm** (`rf60_round1_realistic`, RF-33's design): 600 runs. Flow, bottleneck and narrow passage, each
  with a realistic crowd (30 seeds) and a stress crowd (10 seeds).
- **Human targets** (`rf60_head_on`, `rf60_flow_density`, RF-37's and RF-38's designs): 750 head-on runs (pairs at
  1.3 m/s, at Huber et al.'s three speeds, and pairs with one cane user), and 100 flow runs at 15 + 15 and
  75 + 75. The 50 + 50 flow comes from the harm runs.
- **Step 1's agents**: RF-57's silent sessions resolved by their plans alone, equal speeds (243 of 272) and
  with a speed gap (235 of 272).
- The harm run was paused on 2026-11-29 at 54 of 600 runs and resumed on 2026-11-30 (`WORK_LOG-168.md`).
  The runs are deterministic per seed, so the pause changes nothing.

## Results

| | Sidestep rule | Fragile-person rule | Both | Plain ORCA | Step 1 (equal / gap) |
| --- | --- | --- | --- | --- | --- |
| **Harm, verdict of record** (realistic flow, bottleneck, passage) | **helps** (flow), no change, not used | **harms** (flow), no change, not used | helps, no change, not used | – | – |
| Realistic flow: severe conflicts / collisions / gridlocked | 257 / 80 / 0 of 30 | 617 / **376** / **1 of 30** | 265 / 85 / 0 of 30 | 808 / 268 / 0 of 30 | – |
| H1 pass distance, two young adults (0.93 ± 0.17 m) | within, 0.91 | within, 0.80 | within, 0.80 | outside, 0.51 | within 0.93 / 0.92 |
| H2 with an older adult (0.79 ± 0.18 m) | within, 0.91 | within, 0.64 | within, 0.86 | outside, 0.51 | within 0.93 / 0.95 |
| H3 starts turning earlier the faster it walks | **opposite**, 0 of 30 seeds (6.31, 6.11, 6.26 m) | agrees, 22 to 8 | **opposite**, 0 of 30 | agrees, 30 to 0 | not comparable |
| H6, H7 | not comparable | not comparable | not comparable | not comparable | agrees / H6 not shown, H7 agrees |
| H8 | not shown (2 to 1) | not shown (2 to 1) | not shown (2 to 1) | not shown (3 to 0) | agrees / agrees |
| C1 the flow separates by side | agrees, 40 of 50 runs | not shown, 25 of 50 | agrees, 40 of 50 | **opposite**, 3 of 50 | not comparable |
| C3 speed falls with density | agrees | agrees | agrees | agrees | not comparable |
| H4, H5 slowing (no verdict): share slowing > 0.1 m/s | 0.00 | 1.00 | 0.27 | 1.00 | 0.95 / 0.95 |
| Cane pairs, H2 | within, 0.91 | within, 0.80 | within, 0.80 | outside, 0.51 | within 0.92 / 0.94 |
| RF-14 grade | Partly supported | Partly supported | – | – | – |

Every comparison but H5's is in a setting unlike the study's (`report.md`).

## Findings

1. **The sidestep rule is the first extracted rule to pass at a human distance.** Pairs pass 0.91 m apart,
   within H1 and H2. Round 1's left-turn rule and plain ORCA pass at about 0.5 m, two bodies touching. In
   the realistic flow it helps on every measure: severe conflicts 808 → 257, collisions 268 → 80,
   throughput 76 → 149 a minute, and the two directions separate (C1) where plain ORCA's do not.
2. **But it turns at the wrong time.** It starts its step about 6.2 m before the closest point at every speed
   (6.31, 6.11, 6.26 m at 1.15, 1.42 and 1.78 m/s). People start 2.1, 2.4 and 2.7 m out, and earlier the
   faster they walk (Huber et al. 2014, H3). So it is **opposite on H3**, 0 of 30 seeds the study's way.
   `[inferred]` The rule's condition is only a heading difference of at least 120°, with no distance or
   time. So the step starts as soon as the pair is matched as a head-on, at a distance that does not
   depend on speed. A condition on time to the meeting, not distance, would make an earlier start at a
   higher speed possible. That would be a new rule version, for the user to decide.
3. **It also never slows** (share slowing 0.00). That agrees with Huber et al. (H4) and not with Moussaïd et
   al. (H5). The studies disagree, so this is reported, not judged.
4. **The fragile-person rule harms in the realistic flow.** It gridlocked one seed of 30 (30919), where plain
   ORCA did not, and made more collision episodes (9 better, 21 worse seeds, p 0.043). Mean collisions
   rose from 268 to 376. Its condition matches only some pairs in the crowd (about 13 of 100 people have
   a cane, a suitcase or a phone). So `[inferred]` some pairs step right and slow while the pairs around
   them keep plain ORCA's mixed sides: the flow does not separate (C1 not shown, 25 of 50 runs). With the
   sidestep rule on as well, every head-on takes the same side and the harm goes away (both: helps).
5. **Under its own condition the fragile-person rule does what it says, and it looks human.** In the stress
   flow (48 of 100 people with a cane, a suitcase or a phone) it helps. In pairs with one cane user it
   matched all 30, and the pair passes 0.80 m apart (within H2). But it is symmetric: both people step
   aside, so the other does not give the cane user more room (lateral share 0.50, 18 to 12, p 0.36). Step 1's
   agents do give more room (0.55 and 0.53, p < 0.01). RF-58's extracted rule had only the other person
   adapting; RF-59's translation made it a rule for both.
6. **Round 1's cane rule harmed the same way** (RF-33: gridlock on 1 of 30 realistic seeds). In both cases a
   rule that only some pairs in a crowd follow broke the flow, while the same rule in every pair did not.
   `[inferred]` This points to a mixed crowd, not the action, as the cause. It is not tested here.

## Under the promotion table adopted on 2026-10-31

(`docs/human-targets.md`, section 6: promote a rule that does not harm in a realistic scenario (RF-18), is
supported or partly supported (RF-14), and has no applicable target outside or opposite (RF-37).)

| Rule | Harm (RF-18) | Evidence (RF-14) | Targets outside or opposite (RF-37) | Cell |
| --- | --- | --- | --- | --- |
| `ext_head_on_47a47cc01b` (sidestep) | does not harm (helps) | Partly supported | **H3 opposite** | **does not harm / otherwise: stays staged, labelled H3** |
| `ext_head_on_01d05eb8ef` (fragile person) | **harms** (realistic flow) | Partly supported | none (C1 not shown; H6, H7 not comparable; H8 not shown) | **harms / supported, no target missed: a finding, record why** (finding 4) |

- **Neither rule is promoted.** Nothing has been added to or removed from `rule_db/`. Promoting is the
  user's decision, as in RF-14.
- The table is about single rules. The "both" arm also does not harm, but it is opposite on H3 through the
  sidestep rule.
- **Not counted against either rule**, as the table says: the targets that are not comparable or not shown
  (H6, H7, H8, and C1 for the fragile-person rule), and the side. Both rules keep to the right. For
  Singapore no study gives the side, and the official guidance says left (`rf60_rf59_rules.md`).

## Limits

- The rules were run as RF-59 translated them. The sidestep rule's condition (the other has already
  drifted to this person's left) was lost in translation (RF-59). With that condition, the step might start
  later than it does here (not tested).
- In rule-set evaluation a cane, a suitcase or a phone changes only what a rule reads. Everyone walks at
  1.3 m/s with a 0.25 m body.
- H3 comes from a study in which only one walker avoided. Here both do. The start of turning is a
  property of the encounter's detection as much as of the rule (finding 2).
- No study read is about a cane, a suitcase or a phone in a head-on meeting, so the who-adapts rows are
  described, not judged.
