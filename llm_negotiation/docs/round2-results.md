# Round 2 results: two people meet at a narrow passage (RF-15, issue #70)

What round 2 found, for the interim report (due 25 January 2027) and the next supervisor meeting. Round 2 was closed
by the user on 2026-12-13, after RF-72. Round 1's results are in `docs/round1-results.md` and
`docs/round1-results-update.md`; this document uses the same conventions.

**Every number has a source.** Paths are from the repository root; `runs/` means `llm_negotiation/runs/`. No model was
called for this document.

**How to read the claims.** These are results about an LLM (`deepseek-flash`, with and without thinking mode) in a
simulated passage, not findings about people, except where section 4 compares them with published studies.
"Resolved" means the agents' own plans, replayed with no collision avoidance between them (`plan_only`), got both
people past with no collision, near miss (closer than 0.1 m) or deadlock. The gate is round 1's: at least 0.50 of the
32 design sessions (repeat 1 of 16 cells and 2 geometries) resolved.

Contents: 1. In short. 2. The set-up. 3. Step 1: can the agents resolve it? 4. Steps 2 and 3: the rules. 5. Step 4:
the factors. 6. The full simulation. 7. Method, limits and cost. 8. What round 2 means for round 3.

## 1. In short

| Question | Answer |
| --- | --- |
| Can the agents resolve a meeting at a narrow passage? | **No.** The gate failed in every set-up: 0 to 7 of 32. Round 1's corridor, same set-up: 232 of 256 (RF-61) |
| Why not? | With thinking off, both walk in as if two could pass; with thinking on, both wait for the other. When one does wait, they stop before the passage but too near its centre line, in the way of the one coming out |
| Did anyone back out to let the other through? | Almost never with thinking off (at most 1 session a run; none in RF-19, where backing out is the only way). With thinking on, someone walked back in 67 of 128 sessions, never in a first plan, but only 5 of those resolved: the one who backed out stayed on the centre line, or the other was waiting too |
| Did any protocol change help? | No: asking again at a stand-off (RF-70), asking one at a time (RF-71) and talk (RF-72) all left the gate at 5 to 7 of 32 |
| Did talk help? | They talk like people ("Excuse me, coming through" / "Of course, go ahead"), and the one who asks usually goes first, but the plans do not follow the words |
| What rule lies behind it? | Extracted from the 33 resolved sessions (the user's decision, although the gate failed): keep right, and give extra room to someone older or aided. Only extra room resolves the passage in a simulator |
| Does a rule match people? | Extra room is partly supported (for age only); keep right has no evidence. No reference from the model checked out |
| Is any rule promoted? | **No.** Every rule makes a crowd at the passage worse than plain ORCA |
| What drives the decision? | Who passes first follows who is nearer the passage. A suitcase lowers resolution with thinking off (RF-68, RF-70); nothing survives Holm's correction elsewhere |

## 2. The set-up

Round 2 used round 1's set-up as it stood after RF-61: core template `resolve_v12`, the full description out to 10 m
(`llm_view_v2`), `keep_line_replan` with up to 6 decision points, the turn-taking exchange, `deepseek-flash`. RF-19's
design: 8 core factors in 16 cells, 2 geometries, 4 repeats, 128 sessions, silent unless stated.

- **The passage:** a stretch 0.80 m wide and 4.0 m long between corridors 1.75 m wide; bodies 0.50 m wide (0.70 m with
  a suitcase). Its width and length are placeholders, not measured from a real place.
- **Two layouts.** RF-19: the two stand face to face inside the stretch, 0.3 m apart. RF-68 onward: they walk towards
  each other from its two ends, 8.0 m apart, each 2 m from its end, or 1 m and 3 m (case set `rf68_passage_v2`).

| Run | Issue | What changed from the run before | Report |
| --- | --- | --- | --- |
| RF-19 | #75 | round 2's screen, face to face inside the stretch | `runs/rf19_round2_passage_screening/comparison_report.md` |
| RF-68 | #185 | met from the two ends | `runs/rf68_round2_passage_from_ends/comparison_report.md` |
| RF-69 | #189 | thinking mode on | `runs/rf69_round2_passage_thinking/comparison_report.md` |
| RF-70 | #190 | thinking off; asked again when both stand still for 1.0 s (`protocol.standoff_reask_s`, new) | `runs/rf70_round2_passage_standoff/comparison_report.md` |
| RF-71 | #193 | and asked again one at a time, 1.0 s apart (RF-65's options) | `runs/rf71_round2_passage_standoff_one_at_a_time/comparison_report.md` |
| RF-72 | #195 | RF-70 in the talk condition | `runs/rf72_round2_passage_talk/comparison_report.md` |
| RF-20 | #76 | extraction, translation, verification and the crowd test | `runs/rf20_round2_passage/report.md` and below |

## 3. Step 1: can the agents resolve it?

| Run | Gate: design sessions resolved | All sessions resolved | Run ends: passed / collision / deadlock |
| --- | --- | --- | --- |
| RF-19 | 0 / 32 | 0 / 128 | every session a collision |
| RF-68 | 7 / 32 (0.22) | 33 / 128 | 70 / 37 / 21 |
| RF-69 (thinking on) | 3 / 32 (0.09) | 16 / 128 | 27 / 53 / 48 |
| RF-70 | 7 / 32 (0.22) | 34 / 128 | 70 / 45 / 13 |
| RF-71 | 5 / 32 (0.16) | 23 / 128 | 68 / 54 / 6 |
| RF-72 (talk) | 7 / 32 (0.22) | 30 / 128 | 67 / 44 / 15 (2 handed to ORCA) |

Sources: each run's `analysis/gate.md` and comparison report; run ends from its `sessions/`. Paired comparisons with the run before (McNemar, on
the 32 design sessions) found no significant difference anywhere; over all 128 sessions, only RF-69 against RF-68
reached p < 0.05 (31 lost, 14 gained, p 0.016; the 128 are 4 repeats of 32 cells, not independent).

**What the agents do.**
- **Face to face (RF-19),** no first plan backs up (0 of 256); most walk on or creep to "squeeze past", and 79 of 256
  first replies were unreadable, mostly distances already passed.
- **Thinking off (RF-68),** 236 of 256 first plans step aside (median 0.35 m) and keep walking: the model treats the
  passage as one two people can share, although the prompt gives both widths.
- **Thinking on (RF-69),** 231 of 256 first plans step aside and wait, and 248 of 256 first reasonings plan to let the
  other go first. In 104 sessions both wait; 9 resolve. Thinking on also keeps left (173 of 256 reasonings say so),
  as in round 1's RF-62.
- **Asked again at a stand-off (RF-70),** both now go: in 28 of 46 stand-offs both walked on. It closed a protocol gap
  RF-69 found (deadlocks where nobody was asked again: 12 of 48 in RF-69, 0 in RF-70) but not the failure.
- **Asked one at a time (RF-71),** stand-offs mostly did not form (the re-ask fired in 7 sessions, against 28), and
  collisions rose (54).
- **Talking (RF-72),** someone spoke in 115 of 128 sessions. In 53, one asked to go and the other offered to give way;
  the one who asked went first in 34, but only 14 of the 53 resolved. In 26 of them the one who said "go ahead"
  planned to keep walking.

**Where they wait** (`runs/rf72_round2_passage_talk/analysis/where_they_wait.md`, from the replays of RF-68 to RF-72).
Almost every wait happens just before the stretch, not inside it (RF-72: 132 of 145 waits; median 0.3 m before its
end; RF-69: 1.1 m before). What separates success from failure is the step aside. Where exactly one person waited
before the stretch, and got at least 0.6 m off the centre line (two body radii and the 0.1 m margin):

| Run | Stood clear: resolved | Stayed in the way: resolved |
| --- | --- | --- |
| RF-68 | 24 / 58 | 3 / 12 |
| RF-70 | 25 / 52 | 1 / 15 |
| RF-71 | 18 / 59 | 1 / 23 |
| RF-72 | 22 / 55 | 1 / 22 |
| RF-69 (thinking on) | 1 / 2 | 10 / 41 |

The sidesteps the agents plan are 0.3 to 0.5 m, in a corridor 1.75 m wide. Standing clear is close to necessary but
not enough: in RF-72's 33 failures with the waiter clear, 13 passed with a near miss, 8 collided and 12 ended stuck.

**Backing out** (`runs/rf72_round2_passage_talk/analysis/backing_up.md`, from the decision logs, the replays and
RF-69's reasoning; asked by the user on 2026-12-14). The reply format lets a step walk backwards (`back_up_m`). A
person counts as having walked back if they moved at least 0.2 m back along the corridor.

| Run | Plans that walk back | Sessions where someone walked back | Of those, resolved |
| --- | --- | --- | --- |
| RF-19 (face to face inside) | 0 of 194 | 0 | – |
| RF-68 | 1 of 1,015 | 0 | – |
| RF-69 (thinking on) | 147 of 1,312 | 67 (one person 42, both 25) | 5 |
| RF-70 | 1 of 1,090 | 1 | 0 |
| RF-71 | 5 of 865 | 1 | 0 |
| RF-72 (talk) | 0 of 1,115 | 1 | 0 |

- **No first plan walks back, in any run.** With thinking off, few replies even mention it: of 101 mentions of backing
  in RF-68 and RF-70 to RF-72's replies, 21 are "pick my pace back up" and 55 describe the other person as walking
  backwards (mostly a description error; section 7). The other 25 include "step back toward the middle" (a sidestep)
  and the one RF-71 session that did back out. In RF-19, where both start inside the stretch and backing out is the
  only way through, no plan walks back and every session collides.
- **With thinking on, it comes late.** RF-69's 147 plans that walk back come at decision points 2 to 6, 100 of them at
  the last two; they follow a plan that was failing. A typical plan: "back out of the narrow stretch" about 1.0 m,
  then stand still until the other passes (98 of 147).
- **It rarely clears the way.** Where one person walked back (42 sessions), they usually started just inside the
  stretch (median 0.21 m) and ended a median 0.75 m before it, but straight back along the centre line: only 5 then
  stood at least 0.6 m off it. If the other came through and the backer stood clear, 3 of 5 resolved; on the centre
  line, 1 of 22 (14 collisions). In 15 sessions the other never came: they were waiting too (14 deadlocks). Where both
  walked back (25), 1 resolved. Of 45 plans that followed a back-up with a sidestep, the median sidestep was 0.45 m
  (11 asked for 0.6 m or more); one step cannot both walk back and sidestep, so the reply needs two.
- **Why so rarely, as far as the logs show.** The first plan is made 5 to 10 m before the passage, when walking back
  is not needed; thinking-off agents then believe both fit. Thinking-on agents weigh it and mostly decide waiting is
  enough: 795 of 1,643 reasonings mention backing or walking backwards, and 56 of those say within a few words that it
  is not needed ("Could we yield by backing up? Not needed. Stop before entrance and step aside"). That the model
  rarely thinks of walking backwards at all is an inference, not measured.
- **The outcome column overstates it.** `backed_up_*` in each run's outcomes counts any movement against the path's
  heading, so a diagonal sidestep counts (RF-69: 69 sessions by the column, 67 by movement). The numbers above use
  movement along the corridor.

**Who passes first** follows who is nearer the passage: where one starts 1 m from it and the other 3 m, the nearer one
passed first in 16 of 17 resolved sessions in RF-68 and 10 of 11 in RF-69.

**Readable replies.** First replies unreadable: RF-19 79 of 256; RF-68 9; RF-69 4; RF-70 10; RF-71 21; RF-72 13. The
commonest refused plans are a distance condition with nobody in view, a sidestep while standing still, and a step that
starts "when the other passes" (`other_passes`), which the reply format does not offer. Of 71 replies in RF-68 to
RF-71 that tried `other_passes`, 59 kept walking, so accepting it would not have added waiting (`WORK_LOG-195.md`).

## 4. Steps 2 and 3: the rules and how they compare with people

Extraction (`runs/rf20_round2_passage/report.md`; RF-11's method with `extract_v2`, from RF-68's 33 resolved sessions
over all repeats, held out by cell):

| Rule | Found in | Held out | Baseline | Simulator (ORCA, RF-68's passage sessions) | Evidence (published studies) | Promoted |
| --- | --- | --- | --- | --- | --- | --- |
| Extra room for someone slower, older or aided | 2 of 3 runs | 0.67 | 0.50 | resolves 22 of 24 (plain ORCA 0) | Partly supported (age only) | no |
| Keep to your own right | 2 of 3 | 0.72 | 0.72 | resolves 0 of 24 | No evidence, leaning against | no |
| No stopping in the first plan | 2 of 3 | 1.00 | 1.00 | resolves 0 of 24 (sidestep lost in translation) | Partly supported, indirectly | no |
| No signal | 3 of 3 | 1.00 | 1.00 | not expressible | not graded (restates the condition) | no |
| The older or aided one passes first; or the one nearer | 1 of 3 (not kept) | 0.83 | 0.50 | not translated | closest to the human evidence | no |

Sources: `runs/rf20_round2_passage_translation/translation_report.md` (rule format 4, the replay on the source
sessions) and `literature/rule-verification/evidence/rf20_round2_passage.md` (RF-14's procedure).

- **References:** 0 of the extractor's 17 references and 0 of 256 debrief sources checked out. Two agents stated
  Singapore rules that are wrong (that it drives on the right; the UK's rule for walking with no footpath).
- **The human evidence:** extra room is backed for age (the young give way to the old and slow more, also at a 90 cm
  gap: a 2024 thesis read from its summary only, and a 2021 open study); nothing was found on canes, suitcases or
  phones. At passages this narrow, studies describe people taking turns, often in groups, with someone waiting: the
  behaviour none of the agents' rules contains.

## 5. Step 4: the factors

RF-8's analysis with Holm's correction, each run's `analysis/report.md`:
- **RF-68:** a suitcase on person 1 cuts resolution, 4 of 64 against 29 of 64 (OR 0.07, Holm p 0.001): both then give
  way. **RF-70:** the same effect (OR 0.12, Holm p 0.028); an assertive person 1 means fewer decision points.
- **RF-69 and RF-71:** nothing survives Holm.
- **RF-72:** nothing on resolution; a person who holds their ground is far less likely to plan to slow (OR 0.09, Holm
  p 0.004).
- **Who passes first** follows position, not persona (section 3).

RF-13's Phase B (interactions and counterfactual pairs, #68) was planned to follow RF-19's screen. With the gate failed
and few factor effects, it was closed as not planned on 2026-12-13 (the user's decision to close round 2).

## 6. The full simulation (RF-18's rerun with rounds 1 and 2)

`runs/rf20_rounds_1_2/comparison.md` (1,360 runs, no model call): RF-67's five scenarios reproduce round 1's rerun
exactly. In a new crowd at the passage (10 + 10 people, 5 m apart, `configs/scenarios/passage_crowd_v1.yaml`) **every
rule harms**: plain ORCA gets everyone through on 16 of 30 seeds, extra room on 7, every other arm and both combined
orders on none. Round 1's keep left and round 2's keep right clash at the passage, and neither priority order helps.

## 7. Method, limits and cost

- **One run per set-up at temperature 1.0.** Between two runs of the same sessions about a quarter change outcome either
  way, so differences of a few sessions are within chance.
- **Placeholders:** the passage's width and length, the 1.0 s stand-off time, the hearing range.
- **The near-miss line (0.1 m) counts passing that close as unresolved.** In RF-72, 22 sessions completed with a near
  miss; people do pass closer than that at narrow gaps, so "resolved" is strict here.
- **The 0.6 m clearance line** in section 3 is geometric, not measured.
- **Backing out is measured from movement** (at least 0.2 m back along the corridor), not from the outcomes'
  `backed_up_*` column, which also counts diagonal sidesteps. The reasoning counts in section 3 are word counts, not a
  reading.
- **The description can say "walking backwards" when the other person sidesteps.** `negsim/resolution/perceive.py`
  (line 172) calls a moving person backing whenever their velocity points at all against their own path, so a slow
  diagonal sidestep reads "They are walking backwards at 0.07 m/s". Prompts with it, and how many give a speed below
  0.3 m/s (almost certainly a sidestep): RF-68 15 (15), RF-70 16 (11), RF-71 24 (20), RF-72 34 (34), RF-69 326 (37).
  Thinking-off agents repeat it ("He is elderly, using a cane, and walking backwards toward the narrow section"). Its
  effect on the outcomes is not measured; changing it would be a new perception option, earlier configs unchanged.
- **The message classes in RF-72** come from a keyword reading checked by hand on 21 messages.
- **Cost.** Round 2's paid calls: USD 5.2863 over 8,607 calls (`llm_negotiation/spend_ledger.jsonl`, by experiment
  name), each run under its own cap: RF-19 0.0859, RF-68 0.2666, RF-20 0.0162 + 0.0018, RF-69 4.0448, RF-70 0.2761,
  RF-71 0.2534, RF-72 0.3414. Balance USD 3.82 on 2026-12-12 (`CLAUDE.md`, Budget).

## 8. What round 2 means for round 3

- **Turn-taking is the missing behaviour.** Round 1's meeting can be solved side by side; round 2's needs one person to
  wait clear of the other's way, and the agents rarely do both parts.
- **Backing out, as a fixed option, is untested.** A reply that walks back can already be written, but it must be put
  together from two steps and sized by the agent, and it nearly always stops on the centre line. RF-49's corridor menu
  had a fixed "step back" (0.5 m; 0 of 6,095 decisions chose it, in a corridor where it is never needed). A fixed
  option "back out of the narrow stretch and stand to one side until they have come through" would test whether the
  model picks the right move when the move is offered whole. It needs a new template version and a paid run; whether
  to build it is the user's decision (the assistant's suggestion: RF-19's face-to-face layout, where it is the only
  way, and RF-68's, with re-asks one at a time so the two do not both choose it).
- **Round 3** (someone behind says "excuse me", #77) needs the person in front to move over far enough for the other to
  pass. Its analysis should measure how far people step aside, not only whether they do.
