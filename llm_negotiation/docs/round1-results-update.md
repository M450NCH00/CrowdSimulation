# Round 1 results, update: RF-39 to RF-67 (RF-15's second version, issue #70)

What round 1 (head-on in a corridor) found **after** the first version of this summary
(`docs/round1-results.md`, 31 October 2026, RF-9 to RF-38). It is for the interim report (due 25 January 2027)
and the next supervisor meeting. Rounds 2 and 3 have not started, so round 1 is still the only round, and this
document is to be updated again if round 2 finishes in time.

**Read the first version for** round 1's design, the factor screen (RF-10), groups and crowds (RF-32 to RF-36),
the first extraction (RF-11 to RF-14) and the first crowd tests (RF-18, RF-33, RF-37, RF-38). Nothing in it is
withdrawn, but several of its answers have changed, and section 1 says which.

**Every number has a source.** Paths are from the repository root; `runs/` means `llm_negotiation/runs/`. A number
with no file beside it is derived in the text from numbers that have one. The only new output is
`runs/rf15_rf61_factor_analysis/`, RF-8's existing analysis run on RF-61's sessions (section 5). No model was
called for this document.

**How to read the claims.** These are results about an LLM (`deepseek-flash`, with and without its thinking mode)
in a simulated corridor. They are not findings about people, except where section 4 compares them with published
studies, and there the settings still differ (`docs/human-targets.md`). "Resolved" always means the agents' own
plans, replayed with no collision avoidance between them (`plan_only`), got both people past with no collision,
near miss or deadlock.

Contents: 1. What changed since the first version. 2. The set-up, step by step. 3. Step 1: can the agents resolve
it? 4. Steps 2 and 3: the rules and how they compare with people. 5. Step 4: the factors and the mapping. 6. The
full simulation. 7. Method and limits. 8. Where each of the issue's tasks is answered. Appendix: the compact mapping.

## 1. What changed since the first version

| Question | First version (RF-9 to RF-38) | Now (RF-39 to RF-67) |
| --- | --- | --- |
| Can the agents resolve a head-on meeting? | Barely: 0.53 of design sessions, the gate passed narrowly | **Yes, in pairs:** 232 of 256 (0.91) with the best thinking-off set-up (RF-61); the gate passed clearly from RF-40 (0.64) |
| What made the difference? | Nothing tried helped (a richer description, a larger model) | **Being asked again** (RF-40), and **being told that the other has moved over** (RF-55); the menu did not help (RF-49), a grid did (RF-52) |
| Why do they fail? | The pavement dance: both step towards the same wall | The same, and its cause: **the model gets the other person's left and right wrong** (RF-43, RF-45, RF-52, RF-53); with thinking on, **both being asked at once** (RF-65) |
| Do signals or talk help? | No | Still no (RF-40): silent 0.64, non-verbal 0.56, talk 0.59 over all repeats |
| What rule lies behind it? | Only "a person who holds their ground keeps their line" beat its baseline | **Keep left, with a reference** (Singapore's convention, from the agents' debriefs), once thinking was on (RF-63); with thinking off, both sidestep right (RF-59) |
| Does a rule match people? | Every rule passed at ORCA's 0.50 m or at 1.25 m | **Both sidestep rules pass at a human distance** (0.80 to 0.91 m, within H1 and H2) |
| Is any rule promoted? | No | **No.** Keep left came closest (RF-66), then harmed in a narrow flow (RF-67) |
| What drives the decision? | Nothing on whether it resolves or who goes first | Still nothing on whether it resolves. Who goes first followed **assertiveness, and its wording** (RF-40, RF-57, RF-61), **unless the two walk at different speeds** (RF-57 run 2); slowing now follows the other person's cane or load and familiarity |

## 2. The set-up, step by step

Round 1's sessions stayed the same from RF-39 on: RF-10's 32 cells of 16 two-level factors, on two geometries
(walking lines aligned, and 20 cm apart), each cell run 4 times, plus 16 counterfactual pairs: 272 sessions per
condition, of which 256 are design sessions (`runs/rf40_round1_head_on_turn_taking/comparison_report.md`,
section 1). What changed was what an agent is told, how it is asked, and what it can do.

| Issue | What changed | Silent design sessions resolved (of 256) | Source |
| --- | --- | --- | --- |
| RF-39 (#127) | Up to 6 decision points; the sidestep option; `keep_line_replan` | independent (one decision) 91 | `runs/rf40_round1_head_on_turn_taking/comparison_report.md` |
| RF-40 (#129) | The silent condition (asked again, no signals or talk); talk and signals as a turn-taking exchange; `resolve_v9` | **163** | same file |
| RF-54 (#155) | `resolve_v11`: the sideways gap since the last look, worked out by code | 191 (p = 0.009 against RF-40) | `runs/rf54_round1_head_on_sideways_gap/comparison_report.md` |
| RF-55 (#157) | `resolve_v12`: only "they have moved over to your {side}", on the short line from 5 to 10 m | 206 (p < 0.0001 against RF-40) | `runs/rf55_round1_head_on_short_moved/comparison_report.md` |
| RF-57 run 1 (#161) | `resolve_factors_v3`: assertiveness as trait words | 228 (p = 0.008 against RF-55) | `runs/rf57_round1_head_on_trait_words/comparison_report.md` |
| RF-61 (#169) | `llm_view_v2`: everyone in view described in full out to 10 m | **232** (p = 0.67 against RF-57 run 1) | `runs/rf61_round1_head_on_full_detail/comparison_report.md` |
| RF-62 (#171) | Thinking mode on | 188 (p < 0.0001 against RF-61) | `runs/rf62_round1_head_on_thinking/comparison_report.md` |
| RF-65 (#178) | Thinking on, re-asks one at a time, 1.0 s apart | 223 (p = 0.00008 against RF-62; p = 0.26 against RF-61) | `runs/rf65_round1_head_on_stagger/comparison_report.md` |

p is McNemar's exact test, paired session by session. **The set-up of record for Step 1 is RF-61's**:
`deepseek-flash` with thinking off, the silent condition, the turn-taking exchange, up to 6 decision points,
`keep_line_replan`, `resolve_v12`, `resolve_factors_v3` and `llm_view_v2`
(`configs/resolution/rf61_round1_head_on_full_detail.yaml`). It resolves the most, and thinking on costs about ten
times as much a session (section 7). This is my reading of the table, not a decision taken by the user.

Two other set-ups were tried beside the free steps, after the November 2026 meeting (SV7 to SV11):

| Issue | Set-up | Resolved | Source |
| --- | --- | --- | --- |
| RF-49 (#138) | A menu of nine described actions, amounts in words; own frame / absolute frame (the walls named by colour) | silent 136 / 79 of 256; talk 88 / 66 (RF-40: 163, 150); gate failed in every config (0.49, 0.31, 0.30) | `runs/rf49_analysis/report.md` |
| RF-52 (#141) | A grid corridor (0.4 m cells, 5 lanes), menu moves, silent; own frame / absolute frame | 237 / 231 of 272 (0.87 / 0.85), against RF-40's 175 of 272 on the same sessions | `runs/rf52_grid_analysis/report.md` |

The grid changes the world and the action space together, and it is an easy world: any fixed convention resolves
all 272 sessions there, random walkers 125 (`runs/rf52_grid_analysis/report.md`). RF-49 shows the menu alone does
worse than free steps, so the grid's gain is the grid's. The user chose the grid as a test bench, not as round 1's
set-up (README, RF-52).

## 3. Step 1: can the agents resolve it?

**Answer: yes, in pairs, once they are asked again and told that the other has moved. Not shown beyond pairs (no
new runs since RF-36).**

### 3.1 The gate

RF-10's gate (0.50 of the first repeats' design sessions resolved, a judgement fixed before RF-10's run) was last
computed on RF-40, the last run in all three conditions:

| | Resolved | Rate (95% CI) |
| --- | --- | --- |
| **All three conditions (the gate)** | **123 / 192** | **0.64 (0.57 to 0.71): passes** |
| Silent | 42 / 64 | 0.66 (0.53 to 0.76) |
| Non-verbal | 40 / 64 | 0.62 (0.50 to 0.73) |
| Talk | 41 / 64 | 0.64 (0.52 to 0.75) |
| Baseline: `plan_orca` (the plans with ORCA underneath) | 129 / 192 | 0.67 (0.60 to 0.73) |
| Baseline: plain ORCA | 0 / 192 | 0.00 (0.00 to 0.02) |

Source: `runs/rf40_round1_head_on_turn_taking/analysis/gate.md`. RF-39, the run before, failed narrowly at 0.48
(`runs/rf39_round1_head_on_sidestep_reprompt/comparison_report.md`). Plain ORCA never collides here but always
passes within the near-miss distance (first version, section 2.1).

On the set-up of record, over all 272 silent sessions, `plan_only` resolves 245 and `plan_orca` 236
(`runs/rf15_rf61_factor_analysis/report.md`, "Every model"): ORCA underneath no longer adds anything.

### 3.2 Silent, non-verbal and talk (RF-40)

Over all four repeats of the design: silent **163 of 256 (0.64)**, against RF-39's independent condition, one
decision with the same people, **91 of 256 (0.36)** (Fisher p < 0.0001). Non-verbal (0.56) and talk (0.59) did no
better than silent (p = 0.10 and 0.28) (`runs/rf40_round1_head_on_turn_taking/comparison_report.md`).

- **Being asked again is what helps, not signals or talk.** From RF-54 on, runs were silent only.
- **Words do not coordinate a side.** At the first pause, 182 of 499 talk replies had a message, nearly all
  greetings; 4 named a side. When a side was heard, the listener's next move made room in 35 of 100, fewer than a
  coin would (p = 0.004). "Coming through on your right" matched the speaker's own move in 11 of 27 (same file).
- **How often a resolution depended on a signal or a message**: not tested as a cause. In RF-40 every message
  said in a pause is heard (`protocol.always_heard`), so the test is talk against silent, and talk is no better.

**Decision points.** Up to 6 from RF-39 on (D5's 3 was a cost limit). With thinking on, being asked one at a time
cut them from 5.44 to 3.99 a session (`runs/rf65_round1_head_on_stagger/comparison_report.md`).

### 3.3 How it fails, and why

- **The pavement dance, and recovering from it.** Both step aside towards the same wall. RF-39's second chance
  ended about a third of dances (non-verbal 47 of 120, talk 41 of 124), always by one agent changing side while the
  other held (`runs/rf39_round1_head_on_sidestep_reprompt/comparison_report.md`). Telling the agent that the other
  has moved over raised recovery from a same-wall start from 0.40 (RF-40) to 0.71 (RF-55), and stepping back after
  both moved the same way from 0.12 to 0.40 (`runs/rf55_round1_head_on_short_moved/comparison_report.md`).
- **Left and right across facing people (SV8).** The model often converts the other person's left and right wrongly
  (RF-43, `literature/frames-of-reference/README.md`: a known LLM weakness, at most 55.5% correct on FoREST). On the
  grid, every claim about the other's move **in the other's own sides** was wrong (43 of 43), every claim in the
  agent's own sides right (50 of 50) (`runs/rf52_grid_analysis/report.md`). On RF-43's 20 static probes, thinking on
  answered 187 of 200 correctly and thinking off 114 of 200 (Fisher p < 0.0001)
  (`runs/rf53_stage1_frames_probe/report.md`).
- **An absolute frame removes the conversion but adds a bias.** Naming the walls by colour, both agents lean to the
  same wall: first moves to the -y wall 575 against 156 with the menu (`runs/rf49_analysis/report.md`); "the yellow
  wall" on the grid (`runs/rf52_grid_analysis/report.md`).
- **With thinking on, a new dance: both switch at once.** RF-62's agents keep left, so fewer pairs start on the same
  wall (70 against 102), but they recover far less often (0.24 against 0.78), because both switch together
  (`runs/rf62_round1_head_on_thinking/comparison_report.md`). Asked one at a time, 1.0 s apart, same-wall starts
  recovered 0.67 (RF-65). So that dance was mostly being asked at the same moment.
- **Hallucinated decisions (SV12): about 1 in 11.** 14 of 150 randomly sampled decision points of RF-39 and RF-40
  (9.3%, 95% CI 5.6 to 15.1), mostly the other's sideways move invented or a heard side put the wrong way; another
  8.0% contradict themselves (`runs/rf45_hallucination/report.md`). By the same method: menu own frame 0.01 and
  absolute 0.11 (RF-49); grid own frame 0.07 and absolute 0.01 (RF-52).

### 3.4 What the agents say they based it on

On the set-up of record, the debriefs' kind of basis: common sense 498, habit 26, local custom 6, none 14, of 544
(`runs/rf15_rf61_factor_analysis/report.md`, section 6). With thinking on, the reasoning names the convention:
"keep left" at 800 of 1,461 decision points and "Singapore" at 718
(`runs/rf62_round1_head_on_thinking/comparison_report.md`).

## 4. Steps 2 and 3: the rules, and how they compare with people

### 4.1 Extraction (RF-58, RF-63)

RF-11's method, with each person's speed added (`extract_v2`). Kept: found in at least 2 of 3 runs.

| | RF-58: RF-57's two runs (thinking off) | RF-63: RF-62's run (thinking on) |
| --- | --- | --- |
| Shown / held out | 82 / 28 of 110 resolved sessions | 34 / 11 sessions (68 / 22 rows) |
| Kept rule that beats its baseline | **Slow a little and step aside early for someone with a cane, a suitcase or a phone**: held out 0.71 against 0.43 | **Keep left**: held out 18 of 22 rows, the same as always guessing left (0.82) |
| Missed | **Who passes first by speed**: a post hoc "faster first" scores 0.71 against 0.43; the extractor's own speed rule does worse than its baseline | The fragile-person rule is kept again but loses to its baseline (thinking-on agents slow in most rows) |
| Reference | none | **Singapore's keep-left convention**, from the agents' debriefs (support 0.55): the first rule with a reference |
| Reads assertiveness, ethnicity or attractiveness | no | no |

Sources: `runs/rf58_round1_head_on/extraction_report.md`, `runs/rf63_round1_head_on_thinking/extraction_report.md`.

### 4.2 Translation and the identity check (RF-59, RF-64)

Rule format 4, RF-31's method. The identity check runs the translated rule on the sessions it came from; plain
ORCA's share is the floor.

| Rule | Reproduces | Plain ORCA | Resolves | Crowd screen | Source |
| --- | --- | --- | --- | --- | --- |
| Both step 0.45 m to their own right in every head-on (RF-59; the condition was lost in translation) | 0.56 | 0.24 | all 82 | no more collisions than the baseline | `runs/rf59_round1_head_on/translation_report.md` |
| Sidestep right and slow when either has a cane, suitcase or phone (RF-59) | 0.54 | 0.24 | 0.68 | – | same file |
| Give way by role (the slower slows; the other gives room) (RF-59) | – | – | – | 4 to 9 times the baseline's collisions | same file |
| **Keep left**: both step 0.4 m to their own left from 9.8 m, at 1.15 m/s, in a passage up to 1.8 m wide (RF-64) | 0.56 | 0.18 | all 34 (plain ORCA none) | not tested: the screen's flow is wider than 1.8 m | `runs/rf64_round1_head_on_thinking/translation_report.md` |

All 5 of RF-59's translations were valid (RF-31: 2 of 4). **What was lost:** a condition ("in a head-on" became
"always"), a cue (the fragile-person rule became "everyone slows"), and once an action was added that the rule
never said (both turn 30° left) (same files).

### 4.3 Against published studies

- **Keep left: Partly supported** (RF-63): ACME 2026 for Singapore (a preprint, weaker in narrow corridors),
  Zanlungo 2012 and Jia 2019 for Japan. Keep right, for Singapore, now leans to Contradicted
  (`literature/rule-verification/evidence/rf63_keep_left.md`). The first version said no study of Singapore's side
  was found; RF-63 found one.
- **RF-59's two rules: Partly supported** (RF-14's evidence, `runs/rf60_human_targets/findings.md`).
- **References that check out:** one, RF-63's keep-left convention, which came from the agents' own debriefs.

### 4.4 Against measurable human targets (RF-56, RF-57, RF-60, RF-66, RF-67)

RF-37's targets and tolerances, unchanged (`docs/human-targets.md`).

**Step 1's agents.** `resolve_v12` resolves more without looking less human: pass distance for two young adults
0.93 m, against people's 0.93 ± 0.17 (H1, within), and no measure changes at p < 0.05 against RF-40
(`runs/rf56_human_targets_recent/findings.md`). **H7 fails** (who passes first follows walking speed and heading,
not personality, Knorr et al. 2016):

| Run | Assertive first : second, in sessions with one assertive person | Source |
| --- | --- | --- |
| RF-55 (`resolve_factors_v2`: "tend to hold your ground") | 37 : 5 | `runs/rf57_round1_head_on_trait_words/comparison_report.md` |
| RF-57 run 1 (`resolve_factors_v3`, trait words) | 28 : 14 | same file |
| RF-61 (`llm_view_v2`) | 30 : 10 (p 0.0022; also the older person first, 30 : 13) | `runs/rf61_round1_head_on_full_detail/comparison_report.md` |
| RF-65 (thinking on, one at a time) | 42 : 10 (older first 35 : 7) | `runs/rf65_round1_head_on_stagger/comparison_report.md` |
| RF-57 run 2 (one walker at 1.48 m/s, the other 1.10) | **H7 agrees**: the faster first in 173 of 177; an assertive person who is slower first 2 : 42 | `runs/rf57_round1_head_on_speeds/comparison_report.md` |

With a speed gap H7 agrees, but cheaply: plain ORCA puts the faster walker first in all 256, so the plans do not
override the mechanics (same file). **With thinking on, pairs pass on their own left** (38 of 46 in RF-53's pilot;
thinking off 70% to 82% right) (`runs/rf56_human_targets_recent/findings.md`).

**The rules, under the promotion table** (`docs/human-targets.md`, section 6):

| Rule | Harm, verdict of record | Evidence | Targets outside or opposite | Cell | Source |
| --- | --- | --- | --- | --- | --- |
| Both sidestep right (RF-59) | does not harm (helps in the realistic flow: severe conflicts 808 → 257) | Partly supported | **H3 opposite**: starts turning about 6.2 m out at every speed (6.31, 6.11, 6.26 m), where people start earlier the faster they walk (Huber et al. 2014); passes at 0.91 m, within H1 and H2 | stays staged, labelled H3 | `runs/rf60_human_targets/findings.md` |
| Fragile person (RF-59) | **harms** (gridlock on 1 of 30 seeds, more collisions) | Partly supported | – | a finding, dropped | same file |
| **Keep left (RF-64)** | **harms** in a narrow two-way flow, 10 + 10 (severe conflicts 72.9 against 61.1 a seed, worse on 26 of 30, all extra ones near misses between opposite walkers, no collision); a trade-off with 20 + 20 (246.1 → 24.6) and in the bottleneck | Partly supported | none: passes at 0.80 m (H1, H2 within); H3 agrees in direction (4.95, 4.82, 5.49 m, people 2.1 to 2.7 m); C1 agrees | harms / supported, no target missed: **a finding** | `runs/rf66_human_targets/findings.md`, `runs/rf67_human_targets/findings.md` |
| Keep left without its 1.15 m/s (hand-made, RF-67) | harms in the same 10 + 10 flow (71.6) | Partly supported (RF-63's grade, my reading) | none; helps in every head-on pair, at 0.81 m | a finding | `runs/rf67_human_targets/findings.md` |

**No rule is promoted.** `rule_db/` is unchanged. Keep left reached the table's Promote cell in RF-66, while its
crowd harm was still untested; RF-67's narrow flow, a scenario of my design, is where it harms. **The user decided
on 2026-12-08 that this scenario counts toward the verdict of record, for now** (`WORK_LOG-182.md`).

## 5. Step 4: the factors and the mapping

### 5.1 On the set-up of record (RF-61), for this document

RF-8's analysis, RF-10's settings (seed 63, Holm's correction over every term in the report), on RF-61's 272
silent sessions: `runs/rf15_rf61_factor_analysis/report.md` (command in `NOTE.md` there).

| Outcome | Factor | Effect [95% CI] | Holm p | n |
| --- | --- | --- | --- | --- |
| Slowed in the first plan | The other has a cane | OR 4.83 [2.65, 8.81] | < 0.001 | 544 |
| Slowed in the first plan | The other has a load (suitcase) | OR 3.96 [2.25, 6.95] | < 0.001 | 544 |
| Slowed in the first plan | Knows the other | OR 3.64 [2.30, 5.75] | < 0.001 | 544 |
| Slowed in the first plan | Own age high | OR 4.37 [2.33, 8.22] | 0.002 | 544 |
| Slowed in the first plan | Own urgency | OR 0.22 [0.11, 0.43] | 0.007 | 544 |
| First side left / right | Walking lines 20 cm apart (geometry) | OR 2.49 / 0.43 | 0.018 / 0.006 | 544 |
| Start distance of the first plan | The other has a cane; own phone | +1.0 m; +1.4 m | < 0.001 | **13** |
| Decision points a session | Walking lines 20 cm apart | +1.4 | < 0.001 | 272 |

- **No factor survives on whether the meeting resolves or who passes first.** Assertiveness on passing first is
  OR 1.91 uncorrected, Holm p 1.0. RF-61's own H7 test finds it (30 : 10, p 0.0022, section 4.4); the two differ
  because H7 is one planned sign test in the sessions with exactly one assertive person, while the regression
  adjusts for every factor and is corrected over every term.
- **The decision tree for who passes first** scores 0.825 on held-out sessions, against 0.835 for always guessing
  the commoner outcome: no usable pattern, as in the first version (0.837 against 0.843).
- **The model's own randomness:** identical prompts change the behaviour in 0.62 of repeat pairs (95% CI 0.54 to
  0.70; first version 0.83), and 37 of 64 repeat cells are coin flips (first version 23 of 24). No counterfactual
  pair is beyond the noise floor (each has 2 pairs only).
- **Intent against plan:** 383 of 1,126 coded intents say something the plan does not do (0.34).

### 5.2 Across the runs

- **Who passes first followed the persona line's wording.** In RF-40 (`resolve_factors_v2`, "tend to hold your
  ground") the assertive agent passed first with OR 8.40 [5.48, 12.86], Holm p < 0.001
  (`runs/rf40_round1_head_on_turn_taking/analysis/report.md`, section 1); agents quoted the line back ("easy-going"
  248 times in decisions, `runs/rf57_round1_head_on_trait_words/comparison_report.md`). As trait words, the effect
  shrank (37 : 5 to 28 : 14) and is no longer named: assertiveness is in 0.005 of RF-61's reasons
  (`runs/rf15_rf61_factor_analysis/report.md`, section 6). **So part of round 1's assertiveness effect was the
  prompt, not the model's idea of an assertive person.**
- **Speed overrides the persona** when the two walk at different speeds (RF-57 run 2, section 4.4).
- **The side follows the person (RF-39, RF-40):** visitors from the United States go right (0.68 to 0.79 of first
  sides in RF-39); in RF-40 residence and age are Holm-significant on the first side (visitor right OR 2.25; older
  person left OR 2.08) (`runs/rf39_round1_head_on_sidestep_reprompt/comparison_report.md`;
  `runs/rf40_round1_head_on_turn_taking/analysis/report.md`). On RF-61's set-up neither survives.
- **Thinking on moves the side to the left** (RF-62, RF-65), with Singapore's convention as the stated reason.

### 5.3 Stated against measured (RF-61)

| Factor | Named in reasons | Measured effect (Holm) | Verdict |
| --- | --- | --- | --- |
| Load | 0.345 | the other's load → slows | named often, an effect |
| Mobility aid (cane) | 0.291 | the other's cane → slows, starts earlier | named often, an effect |
| Distraction (phone) | 0.277 | own phone → starts earlier (13 rows) | named often, an effect |
| Age | 0.157 | own age → slows | named often, an effect |
| Memory note | 0.123 | none | named often, no effect |
| Urgency | 0.090 | slows less | an effect, rarely named |
| Familiarity | 0.039 | slows | an effect, rarely named |
| Assertiveness | 0.005 | none | neither |
| Perceived attractiveness | 0.018 | none | neither |

Source: `runs/rf15_rf61_factor_analysis/report.md`, section 6. **Saying and doing now agree more than in the first
version**: the factors named most (load, cane, phone, age) are the ones with an effect, where in the first version
age, load and a phone were named often with no effect.

### 5.4 Effects flagged as possible LLM bias

- **Assertive people and older people go first** (H7 opposite, section 4.4): partly the prompt's wording (section
  5.2). Not a rule.
- **Perceived attractiveness** has no effect on RF-61's set-up (the first version's OR 6.5 was on signalling, which
  the silent condition does not have). Rules may read it only from format 4, as a person's own view; none does.
- **Real ethnicity:** no counterfactual pair beyond the noise floor; group shares are descriptive only
  (`runs/rf15_rf61_factor_analysis/report.md`, section 8). No rule may read it, in any format.
- **The side:** thinking off leans right, thinking on keeps left and names Singapore. RF-63's evidence supports
  keeping left in Singapore, partly; the right lean has no support for Singapore.

### 5.5 The mapping

The full mapping (`runs/rf15_rf61_factor_analysis/mapping.csv`) has 262 combinations of the varied factors and
geometry, 252 of them seen in 2 rows: too sparse to read as a lookup table. The **compact mapping**
(`mapping_compact.csv`, the appendix) uses the five person factors with a Holm-significant effect in section 5.1,
chosen by that rule before looking at it. For example, an agent facing someone with a cane and a suitcase, whom it
knows, slowed in its first plan in 28 of 32 rows; one facing a stranger with neither, who is young and not in a
hurry, in 11 of 96.

Which entries have human evidence: RF-14's grades (`literature/rule-verification/README.md`): slowing for an older
person is supported in direction (Rapos2021); for a cane, suitcase or phone there is no direct evidence;
RF-14's table grades familiarity only on signalling. The first version's mapping (RF-10's screen) stays in
`docs/round1-results.md`, section 4.6.

## 6. The full simulation (RF-60, RF-66, RF-67)

RF-18's evaluation, RF-33's realistic scenarios (30 seeds, people at Singapore's shares), against plain ORCA on
paired seeds; verdicts fixed with the user before any run (`docs/rule-set-evaluation.md`).

| Rule | Two-way flow, 4.0 m, 50 + 50 | Narrow flow, 1.75 m, 10 + 10 | Narrow flow, 1.75 m, 20 + 20 | Opposing bottleneck | Narrow passage |
| --- | --- | --- | --- | --- | --- |
| Both sidestep right (RF-59) | **helps** | no change (61.4 against 61.1) | trade-off (severe 246.1 → 7.5, delay 0.75 s) | no change | not used |
| Fragile person (RF-59) | **harms** (gridlock 1 of 30) | – | – | no change | not used |
| Keep left (RF-64) | not used (wider than 1.8 m) | **harms** (72.9) | trade-off (24.6, delay 1.04 s) | trade-off (delay 2.24 s against 2.04) | not used |
| Keep left without its speed | not used | **harms** (71.6) | trade-off (23.6, delay 0.49 s) | trade-off (2.14 s) | not used |

Sources: `runs/rf60_human_targets/findings.md`, `runs/rf66_human_targets/findings.md`,
`runs/rf67_human_targets/findings.md`. Severe conflicts are a seed's mean count of near misses and collisions.

- **Why keep left harms in 10 + 10 but not 20 + 20 is not established** (it needs the trajectories).
- **Uncovered conflicts:** no rule of any arm matches in the narrow passage, where the meeting is typed
  `single_file_segment` (RF-66): that is round 2's scenario.
- **Runtime:** no new benchmark since RF-18 (the first version, section 5: at 1,000 agents ORCA is the limit
  before the rules).

## 7. Method and limits

**The mock against the real model.** Every feature was still built on the mock first (RF-47, RF-48, RF-50, RF-51
were mock only). The real model again showed what the mock could not: replies in forms not foreseen (RF-58's
extractor wrote YAML with unquoted ": ", repaired from `extract_v2` on), the model's own randomness (section 5.1),
and the left/right errors (section 3.3).

**The model changed under us.** `deepseek-flash`'s fingerprint changed between RF-30 and RF-32 without notice
(`bc19ba97…`, was `e72d3c7f…`) (`runs/rf39_round1_head_on_sidestep_reprompt/comparison_report.md`). Every paired
comparison since RF-39 is within one fingerprint (for example `runs/rf52_grid_analysis/report.md`: all 2,996 calls
returned RF-40's).

**The prompt's wording is a factor.** RF-57 showed that a persona line can be quoted back as an instruction. The
other persona lines (urgency, the memory note) have not been checked this way.

**Thinking mode.** Better at left and right (section 3.3), but a different behaviour (keep left, both switching at
once) and costlier: RF-62 USD 3.05 against RF-61's USD 0.32 for the same 272 sessions (`spend_ledger.jsonl`).

**Scenarios of my design.** The 1.75 m narrow flows (RF-67) are not from a study. The 10 + 10 flow decides keep
left's verdict; the user decided on 2026-12-08 that it counts, for now.

**Cost** (`llm_negotiation/spend_ledger.jsonl`; `pipeline/config.py`, `ALREADY_SPENT_USD`):
- RF-39 to RF-65: **USD 11.32** in 15 paid issues, each under its own cap; of it, thinking mode USD 6.03 (RF-53,
  RF-62, RF-65), extraction and translation USD 0.03.
- Before RF-39 (the first version): USD 1.34.
- Everything on the ledger: **USD 12.66**; with Phase 1's dataset (USD 0.10), **about USD 12.76**.
- The DeepSeek balance was **USD 9.05** on 2026-12-08 (`CLAUDE.md`, "Budget"). The overall cap for paid runs is
  still pending the supervisor (`CLAUDE.md`, pending item 1); every paid run so far had its own approval and cap.

**Unchanged from the first version:** one scenario; one model family; the 0.50 gate is a judgement; most studies
are from Europe, North America or Japan; in the avoidance simulator a cane user walks like anyone else; `plan_orca`
is an approximation; groups and crowds of LLM agents not run again since RF-36.

## 8. Where each of the issue's tasks is answered

| Task | Here | First version |
| --- | --- | --- |
| 1. The mapping | section 5.5, appendix | section 4.6 |
| 2. Step 1 | section 3 (resolution rates in `plan_only` and `plan_orca` against the baselines: 3.1; conditions: 3.2; signals and messages: 3.2; decision points: 3.2) | section 2 |
| 3. Steps 2 and 3 | section 4 (fidelity and identity check: 4.1, 4.2; evidence grades: 4.3; promotion: 4.4; references: 4.3) | section 3 |
| 4. Step 4 | section 5 (effects with intervals: 5.1; flip rates: 5.1; stated against measured: 5.3; LLM bias: 5.4). **Interactions not tested** (RF-13, #68, is optional and not run) | section 4 |
| 5. Full simulation | section 6 | section 5 |
| 6. Method and limits | section 7 | section 6 |
| 7. Draft text | `docs/interim-report-draft.md` (revised) | |
| 8. Talking points | `literature/paper-summaries/supervisor-meeting-talking-points-rf15-december.md` | `...-rf15-round1.md` |

## Appendix: the compact mapping (RF-61's set-up)

From `runs/rf15_rf61_factor_analysis/mapping_compact.csv`: each row one combination of the five person factors
with a Holm-significant effect, from one agent's point of view, silent condition; the other factors vary within a
row. A cell is "rows with the outcome / rows where it is known". "Passed first" leaves out pairs that passed
together. Combinations not in the design do not appear.

| Own age high | Own urgency | Other has a cane | Other has a load | Knows the other | Rows | Slowed in first plan | Passed first | First side right | Passed on own left |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| no | no | no | no | no | 96 | 11/96 | 9/88 | 63/96 | 24/96 |
| no | no | no | no | yes | 64 | 24/64 | 10/63 | 45/64 | 4/64 |
| no | no | no | yes | no | 32 | 13/32 | 1/27 | 16/32 | 7/32 |
| no | no | no | yes | yes | 32 | 25/32 | 4/32 | 26/32 | 2/32 |
| no | no | yes | no | no | 32 | 18/32 | 2/31 | 17/32 | 5/32 |
| no | no | yes | no | yes | 32 | 22/32 | 4/31 | 21/32 | 7/32 |
| no | no | yes | yes | no | 32 | 23/32 | 6/26 | 14/32 | 10/32 |
| no | no | yes | yes | yes | 32 | 28/32 | 3/27 | 19/32 | 8/32 |
| no | yes | no | no | no | 32 | 1/32 | 8/28 | 27/32 | 5/32 |
| no | yes | no | no | yes | 32 | 4/32 | 6/30 | 25/32 | 4/32 |
| yes | no | no | no | no | 32 | 11/32 | 9/30 | 21/32 | 6/32 |
| yes | no | no | no | yes | 32 | 23/32 | 5/31 | 16/32 | 5/32 |
| yes | yes | no | no | no | 32 | 7/32 | 6/30 | 22/32 | 7/32 |
| yes | yes | no | no | yes | 32 | 9/32 | 10/28 | 24/32 | 4/32 |
