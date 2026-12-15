# Project: Crowd Behaviour Modelling using LLM: Conflict Resolution

## Overview
This is a Final Year Project (FYP). Crowd simulation models the movement/dynamics
of many entities (agents). Simulations can stall when agents have conflicting
actions — e.g. two people trying to cross the same bridge from opposite sides.
This project models conflict-resolution behaviours by extracting them from an LLM,
which is used as a "world model" for how agents should behave.

## Repo layout note
This repository **is** the `CrowdSimulation` working folder. It used to be a
subfolder inside a larger FYP folder and has been split out on its own so it can
be tracked in git / GitHub Desktop. Everything under this repo root IS the
crowd-simulation work — see `README.md` for the directory layout and the live
status of each roadmap step. There is no more need for a `/CrowdSimulation`
prefix on new work; put it directly under the relevant existing folder
(`dataset/`, `pipeline/`, `integration/`), or a new top-level folder here if it
genuinely doesn't fit an existing one.

Three reference documents live **outside this repo**, in the parent FYP folder
(not moved here, not tracked in this git history):
- `ChooZhenMing_FYP_Project_Plan_Strategy.docx`
- `Conflicting Agents Conflict Management in a Multi-agent Systems.pdf`
- `CrowdGym A Crowd Simulation Environment for Reinforcement Learning.pdf`
  — the senior's prior FYP (Goh Chen Wei, NTU AY2025/26), the baseline this
  project improves on.

Check `integration/crowdgym_mapping.md` and `dataset/schema/README.md` first —
they already distil the parts of the CrowdGym report that matter here (AgentType
params, `RL_take_action`, journeys, RiMEA test scenarios). Only ask the user for
the PDF's current path if you need something beyond what's already distilled
there; don't assume a relative path to it still resolves after the move.

## Background — continuation of a senior's project
This FYP continues a senior's prior FYP, **CrowdGym** (see above). Treat their
existing method as the baseline to improve on, not something to redo from scratch.

Goal: improve on the senior's method and ultimately reach a crowd simulation
capable of handling **10,000 agents** without becoming too slow.

## Current task: resolve first, then extract rules (track #55, since 2026-10-20)
At the supervisor meeting of 2026-10-20 the method changed. Until then (issue
#30) an LLM was asked to negotiate or state a conflict rule directly. The work
now follows four steps, tracked in issue #55 and built in issues #56 to #81
(RF-1 to RF-25; RF-16 to RF-25 were added on 2026-10-22, so the RF numbers no
longer follow the order of work, which #55 gives):

1. **Step 1 — resolve.** Test whether LLM agents can resolve a conflict,
   without asking them for a rule.
2. **Step 2 — extract.** If they can, extract the hidden rule or pattern from
   how they resolved it, and ask the LLM for the reference the rule comes from.
3. **Step 3 — verify.** Verify the rule against real human behaviour.
4. **Step 4 — factors.** Include as many factors as possible, find which ones
   actually drive the decision, and build a mapping from factors to decision.

The step numbers are labels, not the order of work: factor screening (RF-10)
comes before rule extraction (RF-11) and verification (RF-14). The rule format
no longer matters much (see "Supervisor decisions"). The code is in
`llm_negotiation/` (negsim); `README.md` has the roadmap and
`llm_negotiation/README.md` the section "Direction since October 2026".

Step 1 follows `llm_negotiation/docs/resolution.md` (decisions D1 to D17),
decided by the user on 2026-10-22 on their own authority, with no supervisor
sign-off needed. An agent's reply says what it physically does (`intent`, then
`steps`), with no `priority` field: who went first is measured in the replay.
Its description follows what a person would perceive (a 75° view to 10 m,
detail within 5 m, hearing from any direction). There are three conditions
(independent, non-verbal, talk), prompting is event-driven, and each agent is
*Amended 2026-11-01 (issue #129, RF-40), the user's decisions:* from RF-40 on, the conditions are
silent (no signal, no talk, but asked again), non-verbal and talk, silent replacing independent; and
signals and talk can be a turn-taking exchange (`protocol.exchange: turn_taking`: the simulation
pauses, one person is asked at a time, and what they signal or say is taken in at once, in full).
Earlier runs keep independent and the real-time exchange, unchanged.
debriefed afterwards for the reference behind its decision. The work goes one
scenario at a time, in rounds (D15 to D17). Architecture section 8.7 holds the
decision record.

Constraints for every RF issue (from #55):
- No paid call unless this file records the supervisor's approval of paid runs
  and the cap for that phase or round (see "Pending sign-offs").
- No reply format may ask an agent who goes first.
- Perceived attractiveness and ethnicity stay off by default. No paid run with
  either switched on until this file records that factor's own ethics sign-off.
  (Since 2026-10-24 real ethnicity replaces the fictional group in this track;
  see "Pending sign-offs", item 3.)
- No rule may read a person's ethnicity (or group), in any version of the rule format.
  *Amended 2026-10-26 (issue #108, RF-31), agreed by the supervisor (see "Supervisor
  decisions"):* perceived attractiveness is readable from rule format 4 only, as a person's
  own view of the other (`self.finds_other_attractive`, inside `own_when`). Rule formats 1 to 3
  still refuse it, and so does format 4 anywhere else.
- Prompt templates are frozen: a wording change means a new template version,
  never an edit.
- Every feature is built and tested on the mock client first.
- Configs and templates from before this track must keep behaving exactly as
  before.
- *Added 2026-11-25 (issue #131, AS1), the user's decision:* the grid environment
  (RF-50 to RF-52) is an add-on. It must not modify the current environment's code;
  ask the user before changing any existing file for it.
- *Added 2026-12-15 (issue #200, RF-74), the user's decision:* **ask one person first.** Every new
  experiment asks one person at a time, never both on the same state: the first question
  (`protocol.first_ask_one_at_a_time: true`) and every re-ask, the stand-off re-ask included
  (`protocol.reask_one_at_a_time: true`), the second person `reask_delay_s` later, unless the user
  states otherwise. And before each experiment run, ask the user to confirm the asking method
  (and anything else to decide) before running it. The user's words: "in future sessions, we should
  always go with the method of asking 1 person first, unless I state otherwise (Please always ask me
  first before deciding prior to each experiment run)". Earlier configs keep their own asking, unchanged.

Budget:
- LLM used for dataset generation: **DeepSeek API** (~$2 credit budget; current
  spend tracked in `pipeline/config.py` -> `ALREADY_SPENT_USD`) — be mindful of
  token usage when touching the prompting scripts.
- The negotiation work's paid calls are logged separately, one line per call, in
  `llm_negotiation/spend_ledger.jsonl`. The total spent is the two added
  together; neither file alone gives it.
- **Balance checked 2026-10-24: USD 1.49** (DeepSeek's balance endpoint; 1.48
  topped up, 0.01 granted), before issue #64's pilot. The records above add up
  to about USD 0.10 of a USD 2.00 credit, so about USD 0.41 is unaccounted for:
  either the credit was not 2.00, or the key was used outside these records.
  Plan caps against the balance, not against USD 2.00 (`WORK_LOG-64.md`).
  After issue #64's pilot (USD 0.075 in the ledger): **USD 1.41**, checked
  2026-10-24. After issue #65's screen (USD 0.290 in the ledger, cap 0.35):
  **USD 1.13**, checked 2026-10-24. After issue #98's comparison (USD 0.050 in the
  ledger, cap 0.08): **USD 1.08**, checked 2026-10-25.
  After issue #100's run on deepseek-v4-pro (USD 0.176 in the ledger, cap
  0.30): **USD 0.91**, checked 2026-10-25.
  After issue #101's run (USD 0.049 in the ledger, cap 0.08): **USD 0.86**,
  checked 2026-10-25.
  After issue #104's run (USD 0.221 in the ledger, cap 0.30): **USD 0.65**,
  checked 2026-10-25.
  After issue #66's extraction (USD 0.023 in the ledger, cap 0.05): **USD 0.64**,
  checked 2026-10-26.
  After issue #67's translation (USD 0.0017 in the ledger, cap 0.03): **USD 0.62**,
  checked 2026-10-26 (0.63 just before it).
  After issue #108's translation and its retry (USD 0.0029 in the ledger, cap 0.05):
  **USD 0.62**, checked 2026-10-26 (the endpoint shows two decimals; 0.62 just before it too).
  After issue #110's run with its pilot (USD 0.0619 in the ledger, cap 0.15): **USD 0.56**,
  checked 2026-10-28 (0.62 just before it).
  After issue #115's run with its pilot (USD 0.1688 in the ledger, cap 0.20): **USD 0.39**,
  checked 2026-10-28 (0.56 just before it).
  After issue #117's run with its pilot (USD 0.0707 in the ledger, cap 0.10): **USD 0.32**,
  checked 2026-10-28 (0.39 just before it).
  After issue #119's run with its pilot (USD 0.1471 in the ledger, cap 0.15, stopped at the cap with 66
  of 72 sessions): **USD 0.17**, checked 2026-10-29 (0.30 just before the rest of the run, 0.32 before
  the pilot).
  Topped up by the user before issue #127's run (the user: "I have topped up up to 5 us dollar"):
  **USD 5.17**, checked 2026-11-01 (5.17 topped up, 0.00 granted).
  After issue #127's run with its pilot (USD 0.9885 in the ledger, cap 1.60): **USD 4.18**,
  checked 2026-11-01.
  After issue #129's run with its pilot (USD 1.2261 in the ledger, cap 1.80): **USD 2.96**,
  checked 2026-11-02.
  Checked again before issue #141's approval: **USD 2.96**, 2026-11-26 (no paid call since #129).
  After issue #141's run with its pilot (USD 0.3476 in the ledger, cap 0.80 over both frames): **USD 2.62**,
  checked 2026-11-26.
  Checked again before issue #138's approval: **USD 2.61**, 2026-11-27 (no paid call since #141; the
  endpoint shows two decimals, and 2.96 less 0.3476 is 2.6124).
  After issue #138's run with its pilot (USD 1.0239 in the ledger over its three experiments, cap 2.00):
  **USD 1.59**, checked 2026-11-27.
  Checked again before issue #144's stage 1: **USD 1.59**, 2026-11-28 (no paid call since #138).
  After issue #144's stage 1 with its pilot (USD 0.2106 in the ledger, cap 0.50): **USD 1.38**,
  checked 2026-11-28.
  After issue #144's stage 2 pilot (USD 0.7702 in the ledger, cap 1.00): **USD 0.61**,
  checked 2026-11-28.
  Topped up by the user before issue #155's run (USD 5): **USD 5.61**, checked 2026-11-28
  (5.61 topped up, 0.00 granted).
  After issue #155's run with its pilot (USD 0.3512 in the ledger, cap 0.60): **USD 5.26**,
  checked 2026-11-28.
  After issue #157's run with its pilot (USD 0.3420 in the ledger, cap 0.60): **USD 4.91**,
  checked 2026-11-28.
  After issue #161's run 1 with its pilot (USD 0.3208 in the ledger, cap 0.60): **USD 4.59**,
  checked 2026-11-29.
  After issue #161's run 2 with its pilot (USD 0.3356 in the ledger, cap 0.60): **USD 4.26**,
  checked 2026-11-29.
  After issue #164's extraction with its unreadable pilot (USD 0.0179 in the ledger, cap 0.10): **USD 4.25**,
  checked 2026-11-29.
  After issue #166's translation with its pilot (USD 0.0025 in the ledger, cap 0.05): **USD 4.24**,
  checked 2026-11-29.
  After issue #169's run with its pilot (USD 0.3219 in the ledger, cap 0.60): **USD 3.92**,
  checked 2026-12-05 (4.24 just before it).
  After issue #171's run with its pilot (USD 3.0514 in the ledger, cap 3.50): **USD 1.00**,
  checked 2026-12-06 (3.92 just before it; the drop, 2.92, is below the ledger's estimate).
  After issue #174's extraction with its pilot (USD 0.0121 in the ledger, cap 0.10, including a second
  call of run 3 made by another session at the same time): **USD 1.00**, checked 2026-12-07 (the
  endpoint shows two decimals; 1.00 just before it).
  After issue #176's translation with its pilot (USD 0.0011 in the ledger, cap 0.05): **USD 0.99**,
  checked 2026-12-07 (1.00 just before it).
  Topped up by the user before issue #178's run (USD 10): **USD 10.99**, checked 2026-12-07
  (10.99 topped up, 0.00 granted).
  After issue #178's run with its pilot (USD 1.9962 in the ledger, cap 3.50, paused at 265 of 272 sessions on
  2026-12-07 and finished on 2026-12-08): **USD 9.05**, checked 2026-12-08 (9.08 just before the last 7 sessions).
  After issue #75's run with its pilot (USD 0.0859 in the ledger, cap 0.50): **USD 8.97**, checked 2026-12-08
  (9.05 just before it).
  After issue #185's run with its pilot (USD 0.2666 in the ledger, cap 0.50): **USD 8.70**, checked 2026-12-09
  (8.97 just before it).
  After issue #76's extraction with its pilot (USD 0.0162 in the ledger, cap 0.10): **USD 8.70**, checked 2026-12-09
  (the endpoint shows two decimals; 8.70 just before it too).
  After issue #76's translation with its pilot (USD 0.0018 in the ledger, cap 0.05): **USD 8.69**, checked 2026-12-10
  (the endpoint shows two decimals; 8.69 just before it too).
  After issue #189's run with its pilot (USD 4.0448 in the ledger, cap 4.50 then 6.00, paused twice and finished on
  2026-12-12): **USD 4.66**, checked 2026-12-12 (8.69 before the pilot; the drop, 4.03, is close to the ledger's).
  After issue #190's run with its pilot (USD 0.2761 in the ledger, cap 0.50): **USD 4.39**, checked 2026-12-12
  (4.66 just before it).
  After issue #193's run with its pilot (USD 0.2534 in the ledger, of which USD 0.0296 is an upper bound on 9 calls that
  failed on a network error; USD 0.2428 measured; cap 0.50): **USD 4.16**, checked 2026-12-12 (4.39 just before it).
  After issue #195's run with its pilot (USD 0.3414 in the ledger, cap 0.60): **USD 3.82**, checked 2026-12-12 (4.16 just
  before it).
  After issue #77's run with its pilot (USD 0.1976 in the ledger, cap 0.50): **USD 3.62**, checked 2026-12-13 (3.82 just
  before it).
  After issue #199's make-way run with its pilot, the baseline's pilot and 2 sessions of the inside run's pilot (USD 0.3421
  in the ledger: 0.3153, 0.0244 and 0.0024; caps 0.60 and 0.40), paused by the user on 2026-12-14: **USD 3.28**, checked
  2026-12-14 (3.62 just before it).

### Phase 1 (on hold): the behaviour dataset
The task from the first supervisor meeting, on hold since the second meeting.
The supervisor wanted a **dataset of typical human behaviours under different
scenarios**, generated by prompting LLMs. The underlying research question:
*do LLMs actually understand human behaviour well enough to be used as agents
in the crowd simulation?*

- Dataset covers everyday scenarios (crossing a road, taking a lift, queuing, ...)
  as well as conflict-causing ones (bottlenecks, crossflow, doorway deadlocks,
  ...) — see `dataset/scenarios.yaml`.
- **Scope confirmed 2026-09-04**: dataset is Singapore-only, organised by age
  group and gender (`dataset/personas.yaml`). The design decisions for how the
  dataset is generated and mapped to CrowdGym (DD1-DD4, e.g. generating per
  persona rather than per persona-pair) are recorded in `README.md` and have
  supervisor sign-off.
- First generation run (`run01`) is done: 420 API calls, 140 aggregated records,
  actual cost $0.097. Automated validation passes format/coverage; a systematic
  "female personas yield more than male" pattern was flagged for supervisor
  discussion — see `dataset/generated/validation_report.md`.

## Roadmap
See `README.md` for the live status of each step. The RF issues, in the order
they are to be worked, are listed in track issue #55. Phase 1's steps (dataset
schema, prompting pipeline, generation, validation, the bridge to CrowdGym) are
in `README.md`, "Order of work (from the plan) and current status".

## Supervisor decisions
Ethics sign-off for the perceived-attractiveness factor (issue #61): approved by the supervisor on 2026-10-24

Ethics sign-off for the real-ethnicity factor (issue #92): approved by the supervisor on 2026-10-24

Rules may read perceived attractiveness (issue #108, RF-31): agreed by the supervisor, reported by
the user on 2026-10-26, "since we want to research on whether it affects decision in real time".
As `docs/pairwise-factors.md` section 7 required, this was the supervisor's decision. It applies
from rule format 4, and only as a person's own view of the other (`self.finds_other_attractive`,
in an own-only condition). Real ethnicity stays unreadable by every rule, in every version. The
ethics-gate sentences for paid runs above are unchanged.

### Meeting of Tuesday 2026-10-20
The user's notes from the meeting, word for word:

> Can prompt LLM to provide the reference where the rule came from
>
> First step is asking LLM to resolve the conflict, and only after that do the rule (and verify the rules with real human behaviour)
>
> The format of the rule is no longer important (Do not focus on this part too much), because we can ask AI to translate those mapping to different simulators.
>
> Our main goal is:
>
> Ask whether LLM can resolve the conflict
>
> If it is able to resolve the conflict, try to find the hidden rule/pattern that it resolves the conflict
>
> We can include as many factors as possible, and try to find which parameters are the one that actually contributes to the decision made by the LLM
>
> After that, verify the extracted rule with real human behaviour
>
> See the factors affecting the decision (See which factors contributes to the decision)
>
> The rule can be more specific (for example the keep left rule)
>
> Can also include more factors (e.g. attractiveness of the agent (represented in a matrix)...) - and there can be a mapping

**Summary (not the supervisor's words; the notes above are the record):**
- Resolve first: test whether LLM agents can resolve a conflict before asking
  for any rule. Only then extract the rule or pattern behind how they resolved it.
- Ask the LLM for the reference a rule comes from.
- Verify extracted rules against real human behaviour. What counts as "real
  human behaviour": published studies only (the user's decision, 2026-10-30;
  see "Pending sign-offs", item 6).
- Include many factors and find which ones actually drive the LLM's decision;
  build a mapping from factors to decision. More factors may be added, for
  example the agent's attractiveness represented as a matrix (an ethics
  sign-off is pending, see below).
- The rule format no longer matters much, since an LLM can translate a rule for
  each simulator. Rules may be more specific, for example "keep left".

### Meeting of November 2026 (after RF-40; exact date not recorded)
The user presented round 1's results (`presentations/2026-11_supervisor_meeting_round1.pptx`).
The user's notes from the meeting, word for word:

> 1. Can try grid environment, because this will limit the action space of the agents, especially for decisions like turning left or right (as this will get rid of the angle stuff)
> 2. Search online on left and right orientation, because deepseek keeps mistaking the other person's left and right as its own elft and right despite already telling it that they are opposite direction facing
> 3. Can test with absolute positioning
> 4. Can have LLM output qualitative (word) description instead of absolute action space
> 5. Describe the action that the LLM can take and have it choose, instead of having it decide the angles and stuff
> 6. Check whether the decisions it made are hallucinated choices (Assess the percentage on the hallucination responses)
> 7. Can tell the agent you are supposed to behave like this person, but no need to speak like the person
> 8. My professor said I can take a look at this and see how they model the agent's decisions: https://labs.ycombinator.com/projects/games/index.html#mindustry-bloopers

*Reported by the user on 2026-11-25, after RF-43, and not part of the notes above:* the supervisor
also said in this meeting, in the user's words, "we can try to run the experiment with thinking mode
on". Numbered SV15 (architecture section 8.8; recorded 2026-11-28, issue #144) and acted on in RF-53
(#144).

**Summary (not the supervisor's words; the notes above are the record):**
- These are suggestions ("can ..."), not instructions. They are numbered SV7 to SV14 in
  `llm_negotiation/docs/architecture.md`, section 8.8, and are acted on in RF-42 to RF-52
  (#131 to #141, track #55).
- *Decided by the user on 2026-11-25, on their own authority* (AS1 to AS9, recorded in
  `llm_negotiation/docs/action-space.md`):
  - **AS1, the grid is an add-on:** it must not modify the current environment's code. It
    lives only in new files with its own entry point, and if an existing file would have to
    change, the user is asked first.
  - **AS4, the menu in the existing corridor** extends the existing code behind a template
    flag, and earlier templates and configs must behave exactly as before.
  - The rest cover the conditions, the menu's amounts, the absolute frame (provisional until
    RF-43), the grid's cells and clash rule, when RF-41 runs, and the order of work.

## Pending sign-offs
Items 1 and 5 are still pending (item 1 was approved for issues #64, #65, #98, #100, #101, #104, #66, #67, #108, #110, #115, #117, #119, #127, #129, #141, #138, #144 (stage 1 and the stage 2 pilot), #155, #157, #161 (runs 1 and 2), #164, #166, #169, #171, #174, #176, #178, #75, #185, #76 (its extraction and its translation), #189, #190, #193, #195, #77 and #199 only).
**Do not treat any of them as approved** until the user records the
supervisor's answer in this file, with a date. Items 2 and 3, the ethics
sign-offs for perceived attractiveness and real ethnicity, were recorded by the
user as approved by the supervisor on 2026-10-24. Items 4, 7 and 8 were decided
by the user on 2026-10-22, on their own authority, as part of the resolution
design (`llm_negotiation/docs/resolution.md`); they need no supervisor sign-off.
Item 6 was decided by the user on 2026-10-30, on their own authority, at the
start of RF-14 (issue #69).

**The code's ethics gates read one exact sentence each**, not the items below:
a paid run that varies the factor is refused until this file holds the
factor's sentence, word for word, with the date. Perceived attractiveness:
`llm_negotiation/docs/pairwise-factors.md`, section 6 (issue #61). Real
ethnicity: `llm_negotiation/docs/ethnicity.md`, section 6 (issue #92). The fictional group:
`llm_negotiation/docs/fictional-groups.md`, section 6 (issue #32; no longer
used in this track). Numbers in brackets are the decisions of track issue #55.

1. **PENDING** — Paid runs, and their cap: a total of about USD 1.80, split per
   phase (#55, 1). Until it is recorded, no paid call. The balance is now
   USD 1.49 (see "Budget"), so the total needs revising.
   - **Approved for issue #64 only, 2026-10-24:** the user confirmed approval of
     paid runs for RF-9's pilot (#64), and only for it, with a cap of
     **USD 0.20** on that experiment's own calls (`experiment_name: rf_pilot`).
     Every other paid run still needs its own approval and cap recorded here.
   - **Approved for issue #65 only, 2026-10-24:** the user approved paid runs for
     RF-10's round 1 screen (#65), and only for it, with a cap of **USD 0.35** on
     that experiment's own calls (`experiment_name: rf10_round1_head_on`; 288
     sessions, about USD 0.25 off-peak, `WORK_LOG-65.md`).
   - **Approved for issue #98 only, 2026-10-25:** the user approved paid runs for
     RF-27's comparison of `resolve_v7` with `resolve_v6` (#98), and only for it,
     with a cap of **USD 0.08** on that experiment's own calls
     (`experiment_name: rf27_round1_head_on_v7`; 88 sessions estimated, 96
     run, independent condition only, USD 0.050 off-peak, `WORK_LOG-98.md`).
   - **Approved for issue #100 only, 2026-10-25:** the user approved paid runs for
     RF-28's run of the same head-on sessions on `deepseek-v4-pro` (#100), and
     only for it, with a cap of **USD 0.30** on its own calls (96 sessions,
     independent condition only, about USD 0.19 off-peak, `WORK_LOG-100.md`). The
     cap covers both of its experiments together: `rf28_round1_head_on_v4pro`
     (6 sessions at a reply cap of 300, USD 0.0116) and, by the user's decision
     the same day, `rf28_round1_head_on_v4pro_cap600` (the run of record, reply
     cap 600, its own cap USD 0.28).
   - **Approved for issue #101 only, 2026-10-25:** the user answered "Yes" to
     recording paid-run approval for RF-29's run of the head-on sessions under
     `resolve_v8` (the sidestep option) on `deepseek-flash` (#101), and only for
     it, with a cap of **USD 0.08** on that experiment's own calls
     (`experiment_name: rf29_round1_head_on_sidestep`; 96 sessions, independent
     condition only, about USD 0.05 off-peak, `WORK_LOG-101.md`).
   - **Approved for issue #104 only, 2026-10-25:** the user approved paid runs for
     RF-30's rerun of head-on's non-verbal and talk conditions under
     `protocol.execution: keep_line` (#104), and only for it, with a cap of
     **USD 0.30** on that experiment's own calls (`experiment_name:
     rf30_round1_head_on_keep_line`; RF-10's design, 192 sessions, about USD 0.24
     off-peak, `WORK_LOG-104.md`).
   - **Approved for issue #66 only, 2026-10-26:** the user answered "Yes I
     approve" to paid runs for RF-11's rule extraction from round 1 (#66), and
     only for it, with a cap of **USD 0.05** on that experiment's own calls
     (`experiment_name: rf11_round1_head_on`; three extraction calls, about
     USD 0.006 each off-peak, `WORK_LOG-66.md`). The user also decided the same
     day that head-on goes on to extraction although its gate passed narrowly.
   - **Approved for issue #67 only, 2026-10-26:** the user approved paid runs for
     RF-12's translation of RF-11's four candidate rules into rule format 3 (#67), and
     only for it, with a cap of **USD 0.03** on that experiment's own calls
     (`experiment_name: rf12_round1_head_on`; four calls, worst case USD 0.028,
     `WORK_LOG-67.md`).
   - **Approved for issue #108 only, 2026-10-26:** the user approved paid runs for
     RF-31's re-translation of round 1's four candidate rules into rule format 4 (#108),
     and only for it, with a cap of **USD 0.05** on that experiment's own calls
     (`experiment_name: rf31_round1_head_on`; four calls, worst case USD 0.043,
     `WORK_LOG-108.md`). *The same day* the user answered "Yes" to retrying the one
     unreadable translation (`x_head_on_6455ca5589`) as a further paid call, inside the
     same cap: USD 0.05 for #108's calls together, of which USD 0.0025 was spent before
     the retry (`experiment_name: rf31_round1_head_on_retry`, its own cap the rest).
   - **Approved for issue #110 only, 2026-10-28:** the user approved paid runs for RF-32's
     round 1 with three or four people (#110), and only for it, with a cap of **USD 0.15** on that
     experiment's own calls (`experiment_name: rf32_round1_group_head_on`; 72 sessions, independent
     condition only, about USD 0.07 off-peak from RF-10's measured cost per call, `WORK_LOG-110.md`).
     The user also answered "Run as built" to the issue's design choices listed there.
   - **Approved for issue #115 only, 2026-10-28:** the user approved paid runs for RF-34's
     non-verbal run of RF-32's group sessions (#115), and only for it, with a cap of **USD 0.20** on
     that experiment's own calls (`experiment_name: rf34_round1_group_head_on_non_verbal`; 72
     sessions, non-verbal condition only, about USD 0.12 to 0.14 off-peak, up to about 0.20 at the
     mock's call count, `WORK_LOG-115.md`).
   - **Approved for issue #117 only, 2026-10-28:** the user approved paid runs for RF-35's
     encounters sampled from crowds (#117), and only for it, with a cap of **USD 0.10** on that
     experiment's own calls (`experiment_name: rf35_crowd_encounters`; 72 sessions, independent
     condition only, about USD 0.07 off-peak from RF-32's measured cost per call, `WORK_LOG-117.md`).
   - **Approved for issue #119 only, 2026-10-29:** the user answered "ok run as built, do with your
     recommendation" to paid runs for RF-36's non-verbal run of RF-35's crowd encounters (#119), and only
     for it, with the recommended cap of **USD 0.15** on that experiment's own calls (`experiment_name:
     rf36_crowd_encounters_non_verbal`; 72 sessions, non-verbal condition only, about USD 0.11 to 0.12
     off-peak from RF-35's measured cost per call, a pilot first, `WORK_LOG-119.md`). The same answer
     keeps D5 as written (a bystander coming into view prompts again).
   - **Approved for issue #127 only, 2026-11-01:** the user approved paid runs for RF-39's run of round 1's
     head-on sessions with the sidestep (`resolve_v8`) in all three conditions, every cell 4 times, under
     `protocol.execution: keep_line_replan` (#127), and only for it, with a cap of **USD 1.20** on that
     experiment's own calls (`experiment_name: rf39_round1_head_on_sidestep_reprompt`; 816 sessions, about
     USD 0.77 to 0.86 off-peak from RF-29's and RF-30's measured costs, a pilot first, `WORK_LOG-127.md`).
     The user's words: "Approve cap of USD 1.20, but do not do the run first as I have not top up the
     money": no paid call until the user says the balance has been topped up. *The same day* the user
     raised the cap to **USD 1.60** (answering "Raise to USD 1.60"), after the limit of decision points
     went from 3 to 6 and the debrief gained a question (`resolve_debrief_v2`): about USD 1.08 off-peak
     on the mock's calls. *The top-up condition was met on 2026-11-01:* the user said "I have topped up
     up to 5 us dollar in my deepseek api", and the balance endpoint showed USD 5.17. The cap stays
     USD 1.60.
   - **Approved for issue #129 only, 2026-11-02:** the user said "I approve the run" for RF-40's run of
     round 1's head-on sessions in the silent, non-verbal and talk conditions under the turn-taking
     exchange (#129), and only for it, and chose the recommended cap of **USD 1.80** on that experiment's
     own calls (`experiment_name: rf40_round1_head_on_turn_taking`; 816 sessions, about USD 1.2 to 1.6
     off-peak from RF-39's measured cost per call, a pilot first, `WORK_LOG-129.md`). The same day the
     user decided that everyone in the encounter hears a message said in the pause, whatever the
     distance (`protocol.always_heard`), that an answer reaches the first speaker only at its next
     decision point, and accepted `resolve_v9`'s wording and RF-10's gate (0.50) as drafted.
   - **Approved for issue #141 only, 2026-11-26:** the user approved paid runs for RF-52's run of round 1 on
     the grid (#141), and only for it, choosing "RF-52 only, USD 0.80 (Recommended)": a cap of **USD 0.80**
     on that issue's own calls, for both of its frames together (`resolve_grid_v1` and `resolve_grid_abs_v1`;
     RF-51's configs `configs/grid/round1_grid.yaml` and `round1_grid_abs.yaml` with RF-52's own experiment
     names; 272 silent sessions per frame, about USD 0.53 to 0.63 off-peak from RF-51's estimate calibrated
     on RF-40's silent calls, `WORK_LOG-140.md`), run off-peak, a pilot first. The balance was USD 2.96. The
     same day the user chose **RF-10's gate (0.50)** for the grid ("0.50, as before (Recommended)"): the
     share of sessions the agents' own plans resolve, with the grid's measures standing for `plan_only`
     and the ORCA baselines reported as not available. RF-49 (#138) is **not** approved: it needs its own
     approval and cap.
   - **Approved for issue #138 only, 2026-11-27:** the user approved paid runs for RF-49's run of round 1's
     head-on sessions with the menu, in the agent's own frame and in an absolute frame (#138), and only for
     it, choosing "Full run, cap USD 2.00 (Recommended)": a cap of **USD 2.00** on that issue's own calls,
     one total over its three experiments together (`rf49_round1_head_on_menu`, `rf49_round1_head_on_menu_abs`
     and `rf49_round1_head_on_menu_abs_swap`; each config's own cap set to what remains of the 2.00 when it
     starts). 1,120 sessions, silent and talk, about USD 1.45 to 1.77 off-peak from the mock's call counts
     at RF-40's measured cost per call (`WORK_LOG-138.md`), run off-peak, a pilot first. The balance was
     USD 2.61. The same day the user accepted RF-47's and RF-48's choices as built and chose to
     counterbalance which colour is at +y at the same size (`resolve_menu_abs_swap_v1`).
   - **Approved for issue #144 only, stage 1, 2026-11-28:** the user approved paid runs for RF-53's stage 1
     (#144), RF-43's 20 static probes sent 10 times with thinking off and 10 times with it on, and only for
     it, choosing "Approve, cap USD 0.50 (Recommended)": a cap of **USD 0.50** on that experiment's own calls
     (`experiment_name: rf53_stage1_frames_probe`; 400 calls on `deepseek-flash`, about USD 0.08 to 0.50
     off-peak by reasoning length, `WORK_LOG-144.md`), a 40-call pilot first, run off-peak. The balance was
     USD 1.59. Earlier the same day the user said budget was no worry for stage 1 ("I can top up some cash
     later on"). **RF-53's stage 2 is not approved:** it needs its own approval and cap.
   - **Approved for issue #144 only, stage 2 pilot, 2026-11-28:** after stage 1, the user approved a pilot of
     RF-53's stage 2 ("Yes, approve the pilot run first"), choosing "USD 1.00 (Recommended)": a cap of
     **USD 1.00** on that experiment's own calls (`experiment_name: rf53_stage2_pilot_thinking`), and
     "Repeat 1, with pairs (Recommended)": RF-40's silent sessions, repeat 1 of every cell and geometry and
     the counterfactual pairs, 80 sessions, with thinking mode on and everything else RF-40's
     (`configs/resolution/rf53_stage2_pilot_thinking.yaml`; about USD 0.6 to 0.8 off-peak from stage 1's
     reasoning length, `WORK_LOG-144.md`), run off-peak. The balance was USD 1.38. **The full stage 2 is not
     approved.**
   - **Approved for issue #155 only, 2026-11-28:** the user approved paid runs for RF-54's run of RF-40's
     silent head-on sessions under `resolve_v11` (the sideways gap since the last look, #155), and only for
     it, answering "Yes go with your recommendation": all **272 sessions**, with a cap of **USD 0.60** on
     that experiment's own calls (`experiment_name: rf54_round1_head_on_sideways_gap`; thinking off,
     everything else RF-40's, `configs/resolution/rf54_round1_head_on_sideways_gap.yaml`; about USD 0.38 to
     0.46 off-peak from RF-40's measured cost per call, `WORK_LOG-155.md`), run off-peak, a pilot first.
     The user topped up USD 5 before it; the balance was USD 5.61.
   - **Approved for issue #157 only, 2026-11-28:** the user approved paid runs for RF-55's run of RF-40's
     silent head-on sessions under `resolve_v12` (only "they have moved over" on short lines, to separate
     the two halves of RF-54's `resolve_v11`, #157), and only for it, choosing "Approve, cap USD 0.60
     (Recommended)": all **272 sessions**, with a cap of **USD 0.60** on that experiment's own calls
     (`experiment_name: rf55_round1_head_on_short_moved`; thinking off, everything else RF-40's,
     `configs/resolution/rf55_round1_head_on_short_moved.yaml`; about USD 0.33 to 0.45 off-peak from RF-54's
     measured cost per call, `WORK_LOG-157.md`), run off-peak, a pilot first. The balance was USD 5.26.
   - **Approved for issue #161 only, run 1, 2026-11-29:** the user approved paid runs for RF-57's run 1 (#161),
     RF-55's 272 silent head-on sessions with assertiveness as trait words (`resolve_factors_v3`, to test
     whether H7's failure in RF-56 comes from the old line naming the behaviour), and only for it, choosing
     "Approve, cap USD 0.60 (Recommended)": a cap of **USD 0.60** on that experiment's own calls
     (`experiment_name: rf57_round1_head_on_trait_words`; thinking off, everything else RF-55's,
     `configs/resolution/rf57_round1_head_on_trait_words.yaml`; about USD 0.34 to 0.44 off-peak from RF-55's
     measured cost and the mock's call count, `WORK_LOG-161.md`), run off-peak, a pilot first. The last
     recorded balance was USD 4.91. **RF-57's run 2 (a speed difference) is not approved:** it needs its own
     approval and cap. *(Approved the same day: see the next entry.)*
   - **Approved for issue #161 only, run 2, 2026-11-29:** the user approved paid runs for RF-57's run 2 (#161), run 1's
     272 silent head-on sessions (`resolve_factors_v3`) on new head-on cases with a speed gap (case set `rf57_speed_v1`:
     round 1's two geometries, one walker at 1.48 m/s and the other at 1.10 m/s, the user's choices of the same day), and
     only for it, choosing "Approve, cap USD 0.60 (Recommended)": a cap of **USD 0.60** on that experiment's own calls
     (`experiment_name: rf57_round1_head_on_speeds`; thinking off, everything else run 1's,
     `configs/resolution/rf57_round1_head_on_speeds.yaml`; about USD 0.32 to 0.45 off-peak from run 1's measured cost and
     the mock's call count, `WORK_LOG-161.md`), run off-peak, a pilot first. The balance was USD 4.59.
   - **Approved for issue #164 only, 2026-11-29:** the user approved paid runs for RF-58's rule extraction from RF-57's
     two runs (#164), and only for it, choosing "Approve, cap USD 0.10 (Recommended)": a cap of **USD 0.10** on that
     experiment's own calls
     (`experiment_name: rf58_round1_head_on`; three extraction calls with `extract_v2`, retries included, on
     `deepseek-flash`, `configs/extraction/rf58_round1_head_on.yaml`; about USD 0.02 to 0.04 off-peak from RF-11's
     measured cost, worst-case bound USD 0.147, `WORK_LOG-164.md`), run off-peak, one run first as a pilot. The
     balance was USD 4.26.
   - **Approved for issue #166 only, 2026-11-29:** the user approved paid runs for RF-59's translation of RF-58's five
     kept rules into rule format 4 (#166), and only for it, choosing "Approve, cap USD 0.05 (Recommended)": a cap of
     **USD 0.05** on that experiment's own calls
     (`experiment_name: rf59_round1_head_on`; one call per rule with `translate_v2`, retries included, on
     `deepseek-flash`, `configs/translation/rf59_round1_head_on.yaml`; about USD 0.003 to 0.006 off-peak from RF-31's
     measured cost, worst-case bound USD 0.054, `WORK_LOG-166.md`), run off-peak, one rule first as a pilot. The
     balance was USD 4.25.
   - **Approved for issue #169 only, 2026-12-05:** the user approved paid runs for RF-61's run of RF-57 run 1's 272
     silent head-on sessions with everyone in view described in full out to 10 m (`llm_view_v2`, #169), and only for it,
     choosing "Approve, cap USD 0.60 (Recommended)": a cap of **USD 0.60** on that experiment's own calls
     (`experiment_name: rf61_round1_head_on_full_detail`; thinking off, everything else RF-57 run 1's,
     `configs/resolution/rf61_round1_head_on_full_detail.yaml`; about USD 0.30 to 0.45 off-peak from RF-57 run 1's
     measured cost and the mock's call count, `WORK_LOG-169.md`), run off-peak, a pilot first. The balance was
     USD 4.24. It is the first of the two steps the user chose that day; **thinking mode on (RF-53's full stage 2)
     is not approved.**
   - **Approved for issue #171 only, 2026-12-06:** the user approved paid runs for RF-62's run of RF-61's 272 silent
     head-on sessions (`llm_view_v2`) with DeepSeek's thinking mode on (#171), the second of the two steps chosen on
     2026-12-05 and RF-53's full stage 2 in the silent condition only, and only for it, choosing "Approve, cap USD 3.50
     (Recommended)" and "llm_view_v2, vs RF-61 (Recommended)": a cap of **USD 3.50** on that experiment's own calls
     (`experiment_name: rf62_round1_head_on_thinking`; thinking on, `max_tokens` 16000, `timeout_s` 240, everything
     else RF-61's, `configs/resolution/rf62_round1_head_on_thinking.yaml`; about USD 2.3 to 3.0 off-peak and about
     7 hours from RF-53's stage 2 pilot, `WORK_LOG-171.md`), run off-peak, a pilot first. The balance was USD 3.92.
   - **Approved for issue #174 only, 2026-12-07:** the user approved paid runs for RF-63's rule extraction from RF-62's
     run (#174), to extract the keep-left rule the thinking-on agents follow, and only for it, choosing "Approve, cap
     USD 0.10 (Recommended)": a cap of **USD 0.10** on that experiment's own calls
     (`experiment_name: rf63_round1_head_on_thinking`; three extraction calls with `extract_v2`, retries included, on
     `deepseek-flash` with thinking off, `configs/extraction/rf63_round1_head_on_thinking.yaml`; about USD 0.01 to
     0.03 off-peak from RF-58's measured cost, worst-case bound USD 0.115, `WORK_LOG-174.md`), run off-peak, one run
     first as a pilot. The balance was USD 1.00.
   - **Approved for issue #176 only, 2026-12-07:** the user approved paid runs for RF-64's translation of RF-63's three
     kept rules (keep left among them) into rule format 4 (#176), and only for it, choosing "Approve, cap USD 0.05
     (Recommended)": a cap of **USD 0.05** on that experiment's own calls
     (`experiment_name: rf64_round1_head_on_thinking`; one call per rule with `translate_v2`, retries included, on
     `deepseek-flash`, `configs/translation/rf64_round1_head_on_thinking.yaml`; about USD 0.002 to 0.004 off-peak from
     RF-59's measured cost, worst-case bound USD 0.032, `WORK_LOG-176.md`), run off-peak ("Now, if before 06:00 UTC
     (Recommended)"), one rule first as a pilot. The balance was USD 1.00.
   - **Approved for issue #178 only, 2026-12-07:** the user approved paid runs for RF-65's run of RF-62's 272 silent
     head-on sessions (thinking on, `llm_view_v2`) with re-asks one at a time, 1.0 s apart (#178), to test whether
     being asked at the same moment causes RF-62's pavement dance, and only for it, choosing "Approve, cap USD 3.50
     (Recommended)" and "This session runs it (Recommended)": a cap of **USD 3.50** on that experiment's own calls
     (`experiment_name: rf65_round1_head_on_stagger`; `protocol.reask_one_at_a_time: true`, `reask_delay_s` 1.0,
     everything else RF-62's, `configs/resolution/rf65_round1_head_on_stagger.yaml`; about USD 2.6 to 3.3 off-peak
     and about 8 hours from RF-62's measured cost, `WORK_LOG-178.md`), run off-peak, a 20-session pilot first. The
     user topped up USD 10 before it; the balance was USD 10.99.
   - **Approved for issue #75 only, 2026-12-08:** the user approved paid runs for RF-19's screening of round 2 (the
     narrow passage, #75), and only for it, choosing "USD 0.50 (Recommended)": a cap of **USD 0.50** on that
     experiment's own calls (`experiment_name: rf19_round2_passage_screening`; 128 silent sessions on the passage's
     two at-rest layouts, RF-61's set-up with thinking off, the 8 core factors in 16 cells,
     `configs/resolution/round2_passage_screening.yaml`; about USD 0.13 to 0.30 off-peak from RF-61's measured cost
     per call, `WORK_LOG-75.md`), run off-peak, a 10-session pilot first, stopping to ask if the pilot projects past
     the cap. The balance was USD 9.05.
   - **Approved for issue #185 only, 2026-12-09:** the user approved paid runs for RF-68's round 2 on the narrow passage
     met from its two ends (#185), and only for it, choosing "Approve, cap USD 0.50 (Recommended)": a cap of **USD 0.50**
     on that experiment's own calls (`experiment_name: rf68_round2_passage_from_ends`; RF-19's design, 128 silent
     sessions, thinking off, on case set `rf68_passage_v2`, `configs/resolution/rf68_round2_passage_from_ends.yaml`;
     about USD 0.12 to 0.27 off-peak from RF-19's measured cost per call and the mock's call count, `WORK_LOG-185.md`),
     and "From 10:00 UTC (Recommended)": run off-peak, a 10-session pilot first. The reply format stays RF-19's (the
     user, 2026-12-09, "Keep refused, check pilot"): if more than 0.10 of the pilot's first replies are unreadable,
     stop and ask the user before the rest. The last recorded balance was USD 8.97.
   - **Approved for issue #76 only, 2026-12-09:** the user approved paid runs for RF-20's rule extraction from round 2
     (#76), from RF-68's 33 resolved sessions although round 2 failed its gate (the user's decision of the same day,
     "start extract the rules from the 33 resolved sessions"), and only for it, choosing "Approve, cap USD 0.10
     (Recommended)": a cap of **USD 0.10** on that experiment's own calls (`experiment_name: rf20_round2_passage`;
     three extraction calls with `extract_v2`, retries included, on `deepseek-flash` with thinking off,
     `configs/extraction/rf20_round2_passage.yaml`; about USD 0.01 to 0.04 off-peak from RF-58's measured cost on
     prompts of the same size, worst-case bound USD 0.151, `WORK_LOG-76.md`), run off-peak, one run first as a pilot.
     The balance was USD 8.70.
   - **Approved for issue #76 only, translation, 2026-12-09:** after the extraction, the user approved paid runs for
     RF-20's translation of its four kept rules into rule format 4 (#76, tasks 2 and 3), and only for it, answering "yes
     i approve" and then choosing the USD 0.05 option: a cap of **USD 0.05** on that experiment's own calls
     (`experiment_name: rf20_round2_passage_translation`; one call per rule with `translate_v2`, retries included, on
     `deepseek-flash`, `configs/translation/rf20_round2_passage.yaml`; about USD 0.003 to 0.006 off-peak from RF-59's
     and RF-64's measured cost, worst-case bound USD 0.044, `WORK_LOG-76.md`), run off-peak, one rule first as a
     pilot. The user paused the work for the day before the run ("We will continue tomorrow"). The balance was USD 8.70.
   - **Approved for issue #189 only, 2026-12-10:** the user approved paid runs for RF-69's run of RF-68's 128 silent
     round 2 sessions (the narrow passage met from its two ends) with DeepSeek's thinking mode on (#189), the user's
     choice of the same day ("let's try with thinking mode on"), and only for it, choosing "Approve, cap USD 3.50
     (Recommended)": a cap of **USD 3.50** on that experiment's own calls (`experiment_name:
     rf69_round2_passage_thinking`; thinking on, `max_tokens` 16000, `timeout_s` 240 as RF-62, everything else RF-68's,
     `configs/resolution/rf69_round2_passage_thinking.yaml`; about USD 2.0 to 2.7 off-peak, up to about 3.5, and 5 to 7
     hours, from RF-62's measured cost per call and RF-68's call count, `WORK_LOG-189.md`), run off-peak, a 10-session
     pilot first with RF-68's stop rule (more than 0.10 of the pilot's first replies unreadable: stop and ask the user).
     The balance was USD 8.69.
     *The same day, after the pilot* (10 sessions, USD 0.3014, 0 of 20 first replies unreadable, projecting USD 3.86 for
     all 128), the user raised the cap to **USD 4.50**, choosing "Raise cap to USD 4.50 (Recommended)", to run all 128
     sessions.
     *On 2026-12-11*, after the run was paused at 21 of 128 sessions (USD 0.79, about USD 0.04 a session, projecting
     USD 4.8 to 5.5 for all 128), the user raised the cap to **USD 6.00**: "Yes help me raise RF-69's cap to USD6 and
     help me continue #189 (Make sure it is not peak hours)".
   - **Approved for issue #190 only, 2026-12-12:** the user approved paid runs for RF-70's run of RF-68's 128 silent round 2
     sessions (the narrow passage met from its two ends, thinking off) with the stand-off re-ask on
     (`protocol.standoff_reask_s` 1.0 s, the design value proposed in #190, which the user approved: "Yes I approve"), and
     only for it, choosing "Thinking off, cap USD 0.50": a cap of **USD 0.50** on that experiment's own calls
     (`experiment_name: rf70_round2_passage_standoff`; everything else RF-68's,
     `configs/resolution/rf70_round2_passage_standoff.yaml`; about USD 0.3 off-peak from RF-68's measured cost and the
     mock's call count, `WORK_LOG-190.md`), run off-peak, a 10-session pilot first with RF-68's stop rule (more than 0.10
     of the pilot's first replies unreadable: stop and ask the user). The balance was USD 4.66. **A thinking-on rerun is
     not approved.**
   - **Approved for issue #193 only, 2026-12-12:** the user approved paid runs for RF-71's run of RF-70's 128 silent round 2
     sessions (the narrow passage met from its two ends, thinking off, the stand-off re-ask at 1.0 s) with re-asks one at a
     time as well (`protocol.reask_one_at_a_time: true`, `reask_delay_s` 1.0, RF-65's options), and only for it, choosing
     "Approve, cap USD 0.50 (Recommended)": a cap of **USD 0.50** on that experiment's own calls
     (`experiment_name: rf71_round2_passage_standoff_one_at_a_time`; everything else RF-70's,
     `configs/resolution/rf71_round2_passage_standoff_one_at_a_time.yaml`; about USD 0.25 to 0.35 off-peak from RF-70's
     measured cost and the mock's call count, `WORK_LOG-193.md`), run off-peak, a 10-session pilot first with RF-68's stop
     rule (more than 0.10 of the pilot's first replies unreadable: stop and ask the user). The last recorded balance was
     USD 4.39.
   - **Approved for issue #195 only, 2026-12-12:** the user approved paid runs for RF-72's run of RF-70's 128 round 2 sessions
     (the narrow passage met from its two ends, thinking off, the stand-off re-ask at 1.0 s, the turn-taking exchange) in the
     talk condition, the user's choice of the same day ("Talk instead (Recommended)"), and only for it, choosing "Approve,
     cap USD 0.60 (Recommended)": a cap of **USD 0.60** on that experiment's own calls
     (`experiment_name: rf72_round2_passage_talk`; everything else RF-70's, `configs/resolution/rf72_round2_passage_talk.yaml`;
     about USD 0.30 to 0.45 off-peak from RF-70's measured cost and the mock's call count, `WORK_LOG-195.md`), run off-peak,
     a 10-session pilot first with RF-68's stop rule (more than 0.10 of the pilot's first replies unreadable: stop and ask
     the user). The balance was USD 4.16.
   - **Approved for issue #77 only, 2026-12-13:** the user approved paid runs for RF-21's screening of round 3 (someone
     behind says "excuse me", #77), and only for it, choosing "Approve, cap USD 0.50 (Recommended)": a cap of **USD 0.50** on
     that experiment's own calls (`experiment_name: rf21_round3_overtaking_screening`; 192 sessions on the 1.4 m corridor
     (the user's choice of the same day), silent, non-verbal and talk, 16 cells with `headphones` among the factors, 4
     repeats, thinking off, footsteps (2.0 m) and headphones (1.0 m) as placeholders in `llm_view_v3`, `resolve_v13`,
     everything else RF-72's, `configs/resolution/rf21_round3_overtaking_screening.yaml`; about USD 0.15, up to about 0.40,
     off-peak from round 2's measured cost per call and the mock's call count, `WORK_LOG-77.md`), run off-peak, a
     10-session pilot first with RF-68's stop rule (more than 0.10 of the pilot's first replies unreadable: stop and ask
     the user). The balance was USD 3.82.
   - **Approved for issue #199 only, 2026-12-14:** the user approved paid runs for RF-73's runs of round 2's narrow passage
     with the fixed make-way step (`resolve_v14`, #199), and only for them, choosing "Approve, USD 0.60 for both
     (Recommended)": one cap of **USD 0.60** over both experiments together (`experiment_name: rf73_round2_passage_make_way`,
     RF-70's 128 silent sessions met from the two ends, about USD 0.25 to 0.40, run first; and `experiment_name:
     rf73_round2_passage_inside_make_way`, RF-19's 128 silent sessions face to face inside the stretch, about USD 0.10 to
     0.20; each config's own cap set to what remains of the 0.60 when it starts; thinking off, everything else RF-70's and
     RF-19's, `configs/resolution/rf73_round2_passage_make_way.yaml` and `rf73_round2_passage_inside_make_way.yaml`,
     `WORK_LOG-199.md`), run off-peak, a 10-session pilot first in each with RF-68's stop rule (more than 0.10 of the
     pilot's first replies unreadable: stop and ask the user). The last recorded balance was USD 3.82.
     *The same day*, after the pricing page showed that DeepSeek had updated `deepseek-flash` to "V4.1-Flash-1214" (round 2's
     runs were on 1017), the user chose "Also rerun RF-70 on the new model (Recommended)": a same-model baseline, RF-70's 128
     sessions run again unchanged (`experiment_name: rf73_round2_passage_standoff_baseline`,
     `configs/resolution/rf73_round2_passage_standoff_baseline.yaml`; about USD 0.30 from RF-70's measured USD 0.28), with
     a cap of **USD 0.40** on its own calls beside the 0.60 above (USD 1.00 for #199 in all), run off-peak, a 10-session
     pilot first with the same stop rule. The balance was USD 3.62.
2. **Approved by the supervisor, 2026-10-24** — Ethics sign-off for perceived
   attractiveness as a factor (#55, 3). *The user decided on 2026-10-24* that
   attractiveness (both directions) is **in** RF-10's design, because bias can
   affect the decision a person makes. For the code's gate, see above.
3. **Approved by the supervisor, 2026-10-24** — Ethics sign-off for **real
   ethnicity** as a factor. *The user decided on 2026-10-24* that real
   ethnicity replaces the fictional group in this track: Singapore's ethnic
   groups at their resident shares (SingStat, *Population Trends 2026*,
   end-June 2026: 73.9% Chinese, 13.5% Malay, 9.0% Indian, 3.6% Others), built
   in RF-26 (issue #92), and included in RF-10. For the code's gate, see above.
   The fictional group (issue #32) stays only in the rule-generation layer,
   unchanged; its own sign-off is no longer needed for this track. *Earlier
   wording:* whether the fictional group stays, and its ethics sign-off,
   pending since issue #32.
4. **Decided by the user, 2026-10-22** — Whether to add the silent condition
   beside the talk condition (#55, 4): three conditions, namely independent,
   non-verbal and talk (`resolution.md`, D3). (#55's "silent" was what became non-verbal. The
   *silent* condition of issue #129, decided by the user on 2026-11-01, is another one: no signal
   and no talk, asked again; it replaces independent from RF-40 on.)
5. **PENDING** — How far the portable-rules track (#34) is paused: only the
   build (#42 onward), or the remaining literature issues (#35 to #41) as well
   (#55, 5).
6. **Decided by the user, 2026-10-30** — What "verify with real human
   behaviour" means (#55, 6): **published studies only**, RF-14 as written. The
   user's words: "published studies only is what I decided". Observed data
   (recorded pedestrian trajectories, video, field observation in Singapore) is
   out of RF-14's scope, so its task 8 (an observed-data plan) is not done.
   *Earlier wording:* published studies only, or observed data; pending since
   issue #55.
7. **Decided by the user, 2026-10-22** — Which LLM gives the reference for a
   rule: the extractor model that writes the rule from the results, or the
   agents themselves, asked afterwards in a debrief (#55, 7): both, the agents
   in a debrief and the extractor in RF-11 (`resolution.md`, D8).
8. **Lifted by the user, 2026-10-22** — Whether the "no new simulation code
   until the literature review is discussed" instruction is lifted (#55, 2):
   the design needs new simulation code (RF-4, RF-17), and the user is fine with
   adding it. Recorded as unconfirmed in `README.md` from issue #24 until then.

## Notes for Claude Code
- When asked to work on a GitHub issue, follow `github_issue_workflow.md`
- Check `integration/crowdgym_mapping.md` and `dataset/schema/README.md` before
  proposing anything that touches CrowdGym — go back to the original PDF
  (outside this repo) only for details not already covered there.
- Flag clearly when something is a design decision vs. an assumption you're
  making, since supervisor sign-off matters for this project.
- When helping with dataset validation, prioritize methods that are explainable
  and defensible in a report, not just automated metrics.
- `.env` holds the DeepSeek API key. Never print it, commit it, or include it in
  any output — `.gitignore` already excludes `.env` from version control.
