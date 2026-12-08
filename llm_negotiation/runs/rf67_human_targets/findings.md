# RF-67: keep left in a narrow two-way flow, and without its speed (issue #182)

Runs of 2026-12-08, no model call, USD 0. The machine-written tables are `report.md` (human targets),
`../rf67_cane_human_targets/report.md` (pairs with one cane user) and the two rule-set evaluations' own
`report.md` (RF-18's measure): `../rf67_realistic/` and `../rf67_head_on/`. RF-66's findings
(`../rf66_human_targets/findings.md`) are the starting point.

## What was run

- **The rules:**
  - `ext_head_on_4fbf705e5f` v2, **keep left** as RF-64 translated it. In a passage at most 1.8 m wide, both prefer
    the left and, from 9.8 m apart, sidestep 0.4 m left at 1.15 m/s until the other passes.
  - `hand_head_on_keep_left_no_speed` v1, **keep left without its speed**: the same rule with `speed_mps` removed
    and nothing else changed. Hand-made, not extracted (`../rf67_keep_left_variant/make_variant.py`).
  - `ext_head_on_47a47cc01b` v2, RF-59's **right-hand sidestep**, for comparison on the same seeds.
- **The arms:** each rule alone, the reference default set, and plain ORCA.
- **Harm** (`rf67_realistic`, RF-18's method). Done: 550 runs.
  - **A two-way flow 1.75 m wide** `[design]`: RF-33's flow at the head-on corridor's width (Moussaïd et al. 2009),
    by `scenario_overrides` only. At that width each side starts in single file on the centre line. 10 + 10 and
    20 + 20 with a realistic crowd, 30 seeds each; 20 + 20 with RF-18's stress crowd, 10 seeds.
  - **RF-33's bottleneck**, realistic and stress, as in RF-66.
- **Human targets** (`rf67_head_on`, RF-37's and RF-38's designs). Done: 750 head-on runs, with the narrow flows as
  the crowd runs (C1, C3).
- **Step 1's agents** as RF-66's: RF-62 (thinking on) and RF-65 (re-asks one at a time).
- **Runs that may have been written twice.** A pilot meant as 5 runs went on in the background after its timeout,
  beside the full run, until about 179 runs were done (`WORK_LOG-182.md`). The runs are deterministic per seed, so a
  run written twice has the same contents. All 1,300 `measures.json` read back.
- The other arms repeat RF-66's numbers where the scenario and seeds are the same (bottleneck, head-on pairs).

## Results

| | Keep left (RF-64) | Keep left without its speed | RF-59's sidestep (right) | Plain ORCA |
| --- | --- | --- | --- | --- |
| **Harm, verdict of record** (narrow flow 10 + 10, 20 + 20, bottleneck) | **harms**, trade-off, trade-off | **harms**, trade-off, trade-off | no change, trade-off, no change | – |
| Narrow flow 10 + 10: severe conflicts / collisions (mean a seed) | 72.9 / 0 (26 seeds worse, 4 better) | 71.6 / 0 (25 worse, 4 better) | 61.4 / 0 (15 to 14) | 61.1 / 0.13 |
| Narrow flow 20 + 20: severe conflicts / delay s | 24.6 / 1.04 | 23.6 / 0.49 | 7.5 / 0.75 | 246.1 / 0.07 |
| Bottleneck (realistic): severe / delay s | 0 / 2.24 | 0 / 2.14 | 1 / 2.17 | 1 / 2.04 |
| Head-on pairs (RF-18's measure): 1.15, 1.3, 1.42, 1.78 m/s, cane | helps, trade-off, trade-off, trade-off, trade-off | **helps at all five** | helps at all five | – |
| H1 pass distance, two young adults (0.93 ± 0.17 m) | within, 0.80 | within, 0.81 | within, 0.91 | outside, 0.51 |
| H2 with an older adult (0.79 ± 0.18 m) | within, 0.80 | within, 0.81 | within, 0.91 | outside, 0.51 |
| H3 starts turning earlier the faster it walks | agrees, 30 to 0 (4.95, 4.82, 5.49 m) | agrees, 30 to 0 (4.95, 4.86, 5.58 m) | **opposite**, 0 to 30 (6.31, 6.11, 6.26 m) | agrees, 30 to 0 |
| H4, H5 slowing (no verdict): mean change, share slowing > 0.1 m/s | 0.16 m/s, 1.00 | 0.17 m/s, 1.00 | 0.02 m/s, 0.00 | 0.25 m/s, 1.00 |
| H6, H7 / H8 | not comparable / not shown | not comparable / not shown | not comparable / not shown | not comparable / not shown |
| C1 the flow separates by side (narrow flow) | agrees, 60 of 60 runs (all on own left) | agrees, 60 of 60 (all on own left) | agrees, 60 of 60 (all on own right) | agrees, 60 of 60 (own right 0.54) |
| C3 speed falls with density (narrow flow) | agrees, 60 to 0 | agrees, 60 to 0 | agrees, 60 to 0 | agrees, 58 to 2 |
| RF-14 grade | Partly supported (RF-63) | Partly supported, by RF-63's grade of the same behaviour `[design]` | Partly supported (RF-60) | – |

Every comparison but H5's is in a setting unlike the study's (`report.md`). "Severe conflicts" are pairs at tier T3
or T4: a near miss (bodies closer than 0.1 m) or a collision.

## Findings

1. **In a crowd, keep left harms in the smaller narrow flow.** With 10 + 10 in the 1.75 m flow, keep left has more
   severe conflicts than plain ORCA on 26 of 30 seeds (73 against 61 a seed, p 0.00006). All of them are near misses
   between people walking in opposite directions (2,188 pairs over the 30 seeds, against plain ORCA's 1,826); there
   is no collision. Under verdict rule 2, more severe conflicts is harm, so keep left's verdict of record is now
   **harms**. RF-59's sidestep shows no change there (15 to 14 seeds).
2. **In the larger narrow flow it is the reverse.** With 20 + 20 keep left cuts the severe conflicts tenfold (25
   against 246 a seed, every seed better), at about 1 s more delay a person: a trade-off. RF-59's sidestep cuts them
   further (7.5), at 0.75 s.
   - `[inferred, not established]` Why the smaller flow is worse is not shown by these runs. The rule's pair state at
     the end of each pair does not tell which near misses came while the rule was in force. Finding the cause needs
     the trajectories of a few seeds.
3. **The speed was the cost in head-on pairs, as RF-66 inferred.** Without its 1.15 m/s, keep left helps at all four
   speeds and in the cane pairs. Its delay equals plain ORCA's at 1.42 and 1.78 m/s, where the translated rule added
   0.10 and 0.30 s. It halves the extra delay in the narrow flow (0.49 against 1.04 s) and in the bottleneck (0.10
   against 0.20 s). Its pass distance (0.81 m) and start of turning (4.95, 4.86, 5.58 m) are as the translated rule's.
4. **But the speed is not why it harms.** The variant harms in the 10 + 10 flow just as the translated rule does (25
   seeds worse, 4 better). The harm comes from the sidestep to the left, or from when it starts, not from the slowing.
5. **C1 and C3 agree in the narrow flow for every arm, plain ORCA included.** In a 1.75 m corridor where each side
   starts in single file, the two directions separate whatever the rule. So here C1 does not tell the rules apart.
   Under keep left every walker is on their own left, under the sidestep on their own right.
6. **RF-59's sidestep does not harm in the narrow flow either** (no change, then a trade-off). Its standing in the
   table is unchanged: it does not harm, but it is opposite on H3.

## Under the promotion table adopted on 2026-10-31

(`docs/human-targets.md`, section 6: promote a rule that does not harm in a realistic scenario (RF-18), is
supported or partly supported (RF-14), and has no applicable target outside or opposite (RF-37).)

| Rule | Harm (RF-18) | Evidence (RF-14) | Targets outside or opposite (RF-37) | Cell |
| --- | --- | --- | --- | --- |
| `ext_head_on_4fbf705e5f` (keep left) | **harms** (narrow flow 10 + 10) | Partly supported | none (H1, H2 within; H3, C1, C3 agree; H6, H7 not comparable; H8 not shown) | **harms / supported, no target missed: a finding, record why** |
| `hand_head_on_keep_left_no_speed` (without its speed) | **harms** (narrow flow 10 + 10) | Partly supported `[design]` | none (as keep left) | **harms / supported, no target missed: a finding, record why** |
| `ext_head_on_47a47cc01b` (RF-59's sidestep) | does not harm | Partly supported | **H3 opposite** | does not harm / otherwise: stays staged, labelled H3 |

- **Keep left leaves RF-66's "Promote" cell.** Once tested in a crowd, it harms in the smaller narrow flow. Nothing
  has been added to or removed from `rule_db/`.
- **No target misses any more.** C1 now has keep left's own runs and agrees. So RF-66's open question, whether C1
  counts as "not tested" or "opposite", no longer decides the cell.
- **The harm rests on one scenario of my design** `[design]`: the 1.75 m flow with 10 + 10 starting in single file.
  Whether that scenario counts toward the verdict of record, and so whether this harm stands, was the user's decision.
  *Decided by the user on 2026-12-08:* it counts, for now ("We will treat it as if it counts for now"). So the harm
  stands and both versions of keep left are a finding, not promoted. With it, both versions of keep left harm. Without it, both are a trade-off and do not harm. Then the variant would be
  the first rule to help in every head-on pair while meeting every applicable target. But it is hand-made, not
  extracted.
- **Grading the variant by RF-63's grade is my reading** `[design]`. RF-63 graded the behaviour, keeping left in
  Singapore, not the 1.15 m/s speed, and the variant keeps that behaviour.

## Limits

- The narrow flow's start is a lattice of one column a side, on the centre line. A real pavement flow does not start
  that way. A different start (`spawn_pattern: random`) might change finding 1 (not tested).
- Two sizes only (10 + 10, 20 + 20), and the harm is in one of them. Where it turns from harm into a trade-off
  between the two sizes is not known.
- Severe conflicts count near misses as well as collisions. Keep left's harm is near misses only (bodies within
  0.1 m), with no collision.
- In rule-set evaluation a cane, a suitcase or a phone changes only what a rule reads. Everyone walks at the
  scenario's speed with a 0.25 m body.
- H3 comes from a study in which only one walker avoided; here both do (RF-66).
- The side is a parameter by place, not a target, while Singapore's is unknown.
