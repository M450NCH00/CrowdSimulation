# Work Log — Issue #70: RF-15: results summary for the interim report, covering the rounds finished by then

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/70
**Branch:** docs/70-rf15-interim-results-summary (from `origin/feat/110-rf32-group-head-on`, after PR #125 merged)
**Started:** 2026-10-31 14:16 UTC
**Second version:** branch `docs/70-rf15-interim-summary-update` (from `origin/main` after PRs #181 and #183 merged), started 2026-12-08 11:23 UTC

## Understanding the issue

The interim report is due on 25 January 2027. This issue turns the RF results into what the report
needs: the factor-to-decision mapping, the answers of Steps 1 to 4, RF-18's full simulation, the method and
its limits, draft text for the report's methods and results sections, and supervisor talking points. Every
number must trace to a committed report or `cost.json`. Paid: no. Code: none.

**Assumption (stated, not decided by the supervisor):** the issue says it covers the rounds finished by early
January 2027. Only round 1 is finished. The user asked on 2026-10-31 to do RF-15 now, after I proposed
"round 1 now, later rounds added in January". So this version covers round 1 (RF-9 to RF-38) and lists
rounds 2 and 3 as planned work; it is to be updated when later rounds finish.

## Plan

1. Collect the numbers from the committed reports (the digest in #55 is a guide, not a source).
2. RF-10's factor analysis, decision tree and mapping were made under `as_prompted` execution, which undid
   sidesteps (RF-29). Every later result uses `keep_line`. Rerun the existing `python -m analysis`, with
   RF-10's settings, on the `keep_line` outcomes (RF-29's re-execution of the independent condition and
   RF-30's non-verbal and talk): no new code, no model call.
3. Write `llm_negotiation/docs/round1-results.md`: the mapping (task 1) and the results summary (tasks 2 to 6),
   each number with its source file.
4. Write `llm_negotiation/docs/interim-report-draft.md` (task 7).
5. Write the talking points in `literature/paper-summaries/` (task 8).
6. Check every number against its file; README and #55.

## Progress log

### 2026-10-31 14:20 UTC — RF-8's analysis rerun under `keep_line`
- What I did: `python -m analysis` on RF-29's re-execution (independent) and RF-30's outcomes (non-verbal,
  talk), RF-10's settings; output `runs/rf15_round1_keep_line_analysis/` with a `NOTE.md`.
- Why: RF-10's mapping, tree and effects were made under `as_prompted`, which undid sidesteps; every result
  since RF-29 uses `keep_line`. The interim report should use the execution of record. RF-10's folder is
  left as it was.
- Result (`report.md` there):
  - **Nothing on resolution survives Holm** (strongest uncorrected: p1 carrying a load, OR 0.60, p 0.057).
  - Survives: assertiveness, less slowing (OR 0.10) and more signalling (OR 13.6, new under `keep_line`);
    familiarity (OR 445) and attractiveness (OR 6.5) on signalling; a cane, starting earlier (+2.25 m, but on
    13 rows only); the conditions' decision points (+3.4 and +3.5).
  - Decision tree for who passes first: held out 0.837 against 0.843 for always guessing: **no usable
    pattern**, as in RF-10 (0.733 against 0.754).
  - All 80 counterfactual comparisons within the noise floor; 23 of 24 exact-repeat cells are coin flips
    (RF-10: 24 of 24).
  - Mapping: `mapping.csv`.
  - Intent against plan covers non-verbal and talk only (no `decisions.jsonl` in the re-execution); RF-10's
    independent figure stands, since those plans are unchanged.

### 2026-10-31 14:27 UTC — The results summary and the compact mapping
- What I did: `llm_negotiation/docs/round1-results.md` (tasks 1 to 6), each number with its file. Read the
  committed reports (RF-9 to RF-38) for every number; #55's digest only as a guide.
- **Decision (mine, [design]): a compact mapping.** The full `mapping.csv` has 402 combinations, 330 seen
  once: not readable as a lookup table. `mapping_compact.csv` reruns the same analysis with
  `--mapping-factors` set to the four factors with a Holm-significant effect (own assertiveness, knowing the
  other, finding the other attractive, own cane), a rule chosen before looking at it. Every other table of
  that run was identical (checked with `cmp`), so only its mapping is kept.
- Corrections found while checking: the placeholders RF-15's task 6 names (hearing range, eye-contact range,
  change thresholds) were replaced by sourced values on 2026-10-23, so section 6 lists the ones still in use
  instead; RF-14 graded RF-10's effects, so the evidence table says which of them survive under `keep_line`.

### 2026-10-31 14:41 UTC — Draft text, talking points, READMEs
- `llm_negotiation/docs/interim-report-draft.md` (task 7): methods and results as report prose, numbers
  from `round1-results.md`; square brackets mark what is to be decided or filled in.
- `literature/paper-summaries/supervisor-meeting-talking-points-rf15-round1.md` (task 8), in the style of
  the RF-9 notes: findings, the user's decisions (including 2026-10-22's, `docs/resolution.md`), and five
  questions for the supervisor. Option (b) of question 2 (use the agents for ORCA's parameters, not rules)
  is **my proposal**, marked *(my view)*.
- Checks while writing: the exact-repeat set is 8 cells per condition, each run three times in all (its
  design session and two more), which I first described wrongly in the draft and fixed
  (`docs/screening-designs.md`, section 6); the attractiveness decision of 2026-10-26 was the supervisor's,
  so it is not listed under the user's decisions; RF-37's "both rules within on H2" is an average of pairs at
  0.50 and 1.25 m, now said in the summary.
- README rows (top level and `llm_negotiation/`).

## Open questions / risks

- **Round 1 only.** The issue covers the rounds finished by early January 2027; this version covers round 1
  and is to be updated after rounds 2 and 3.
- **The compact mapping is my design choice**, not in the issue. The full mapping is kept beside it.
- **The rerun under `keep_line` changes two Holm results** against RF-10's (assertiveness on signalling, and
  a cane on start distance, the latter on 13 rows). RF-10's report is unchanged; the summary uses the rerun.
- **Debriefs:** `round1-results.md` quotes RF-14's 2,681 debriefs (all of round 1's runs) and the rerun's 576
  (the 288 sessions); both are right for what they count.
- Task 2's "how often a resolution depended on a signal or a message" is answered by RF-30's split (resolved
  with and without a signal seen or a message), not by a causal test.
- For the supervisor (talking points, Part 3): the budget (USD 0.17 left, overall cap pending), the direction
  after round 1, the passing distance, pending item 5, and whether round 1 is enough for the interim report.

## Summary (fill in at the end)

- **What changed:** `llm_negotiation/docs/round1-results.md` (the mapping and the results summary),
  `llm_negotiation/docs/interim-report-draft.md` (draft methods and results), the talking points in
  `literature/paper-summaries/`, `runs/rf15_round1_keep_line_analysis/` (RF-8's analysis rerun under
  `keep_line`, with the compact mapping), README rows.
- **Why:** issue #70's tasks 1 to 8, for the interim report of 25 January 2027, covering round 1.
- **Verified:** every number in the summary was checked against the report or file named beside it; the draft
  and talking points take theirs from the summary. No code changed and no model was called; the rerun used the
  existing analysis with RF-10's settings. Tests: `test_repo_hygiene.py` (the only test that scans the whole
  package) and `test_avoidance_runs.py` (counts run folders): 88 passed; no other test lists every run folder
  (checked by search). The full suite was not run: no code changed (it passed at 2280 on PR #125's merge).

---

# Second version (from 2026-12-08)

## Understanding the update

The user asked on 2026-12-08 to start RF-15 now ("Yes merge them and start RF-15"), after RF-67. Since the first
version (31 October), round 1 went on from RF-39 to RF-67: the silent condition and turn-taking (RF-40), the
November meeting's work (RF-42 to RF-52), thinking mode (RF-53, RF-62, RF-65), the prompt changes that raised the
resolved share (RF-54, RF-55, RF-57, RF-61), a second extraction and translation (RF-58, RF-59; RF-63, RF-64), and
the promotion table (RF-60, RF-66, RF-67). Rounds 2 and 3 have not started. The issue's 2026-11-25 update asks for
RF-39, RF-40 and RF-42 to RF-52 before the interim report (25 January 2027).

**Assumption (mine, stated):** the first version stays as the record of round 1 up to RF-38. The update goes in a new
document beside it, and the draft text and the talking points are revised for the current state. Rounds 2 and 3 stay
planned work; the summary will need a third version if round 2 finishes before January.

## Plan (second version)

1. Read each report from RF-39 to RF-67 for the numbers (README rows as a guide only).
2. Decide whether the factor mapping (task 1) needs rerunning on the current set-up, and whether the existing
   analysis can do it with no new code and no model call.
3. Write `llm_negotiation/docs/round1-results-update.md`: the set-up's history and the current one, Step 1 to 4 and
   the full-simulation results since RF-39, each number with its file.
4. Revise `llm_negotiation/docs/interim-report-draft.md` (task 7) for the current state.
5. New talking points for the next supervisor meeting (task 8).
6. Total cost from the ledger; check every number; README row, #55 and #70 comments, PR.

## Progress log (second version)

### 2026-12-08 11:27 UTC — RF-8's analysis rerun on RF-61's sessions (the mapping, task 1)
- What I did: `python -m analysis` on RF-61's 272 silent sessions, RF-10's settings; output
  `llm_negotiation/runs/rf15_rf61_factor_analysis/` with a `NOTE.md`, and a compact mapping on the five person
  factors with a Holm-significant effect (rule chosen before looking, as in the first version).
- Why: the first version's mapping is from RF-10's screen under `resolve_v6`. Since then the prompts changed
  (`resolve_v9` to `v12`, `resolve_factors_v3`, `llm_view_v2`) and the condition became silent; RF-61 is the
  thinking-off set-up with the highest resolved share (232/256). RF-39 and RF-40 already have this analysis in
  their own folders; RF-54 onward do not.
- Result: **still nothing predicts whether the meeting resolves or who passes first** after Holm (held-out tree
  0.825 against 0.835 for the commoner outcome). Slowing is now driven by the situation: the other has a cane
  (OR 4.8) or a load (OR 4.0), knowing the other (OR 3.6), being older (OR 4.4); urgency slows less (OR 0.22).
  Assertiveness no longer has a Holm effect and is named in 0.5% of reasons (RF-57's trait words). Noise floor:
  identical prompts change behaviour in 0.62 of repeat pairs; 37 of 64 repeat cells are coin flips. Intent
  against plan mismatches 0.34. Full mapping 262 combinations, 252 seen in 2 rows; compact 14.
- Next: the update document.

### 2026-12-08 11:30 UTC — The update document
- What I did: `llm_negotiation/docs/round1-results-update.md` (tasks 1 to 6 for RF-39 to RF-67), each number with
  its file. Read each report's summary for the numbers and spot-checked the README's figures against the reports
  (all matched; three were worded differently in the reports and were read in context).
- **Decisions (mine, [design]):**
  - The first version stays as the record of RF-9 to RF-38; the update sits beside it with a "what changed" table.
  - RF-61's set-up is called **the set-up of record for Step 1** (most resolved with thinking off, a tenth of
    thinking's cost). The user has not decided this; the document says it is my reading.
  - The gate is quoted from RF-40, the last run in all three conditions; later runs are silent only.
- Corrections while checking: RF-63's split (34 shown / 11 held out sessions) and RF-64's plain ORCA floor (0.18)
  replaced placeholders; RF-60's H3 wording fixed (people start turning earlier the faster they walk); paid issues
  since RF-39 are 15, not 13; "a message reached the other in every talk session" was not in any report, replaced
  by what RF-40 says (every message said in a pause is heard).
- Next: the draft text and the talking points.

### 2026-12-08 11:44 UTC — Draft text, talking points, READMEs
- `llm_negotiation/docs/interim-report-draft.md` rewritten (task 7): methods now describe the silent condition,
  re-asking up to 6 times, the turn-taking exchange, the refinements tested in sequence, thinking mode, the menu and
  the grid; results follow the progression 0.53 → 0.91 and RF-58 to RF-67. Square brackets mark two decisions for
  the user (rerun groups and crowds? the 10 + 10 corridor's standing, already decided "for now").
- `literature/paper-summaries/supervisor-meeting-talking-points-rf15-december.md` (task 8): the November
  suggestions and what came of each, findings, the user's decisions since November, seven questions. Item 2's
  recommendation (thinking off goes forward) is **my view**, marked.
- Check while writing: the grid "test bench" decision is dated 2026-11-27 (`docs/action-space.md`), not the 26th
  as I first wrote. RF-46 (#135) was closed as not planned on 2026-12-08, with no paid call.
- README rows (top level and `llm_negotiation/`).

## Open questions / risks (second version)

- **The set-up of record for Step 1 (RF-61's, thinking off) is my reading**, not a decision of the user's. The
  talking points ask the supervisor (Part 4, item 2).
- **Groups and crowds were not rerun** with the refined set-up; the draft reports October's result and asks
  (square brackets) whether to rerun before the report.
- **RF-61's factor analysis has no counterfactual pair with more than 2 pairs**, so its flip-rate verdicts are weak;
  the 37 of 64 coin-flip cells say the model's randomness is still large.
- **H7 and the regression disagree on assertiveness** (a planned sign test p 0.0022 against Holm p 1.0 in the
  regression): both are reported, with why.
- **Interactions (task 4) are still not tested**: RF-13 (#68) is optional and has not run.
- **Keep left's verdict rests on a scenario of my design**, counted by the user's decision of 2026-12-08, "for now".
- If round 2 finishes before January, this summary needs a third version.

## Summary (second version)

- **What changed:** `llm_negotiation/docs/round1-results-update.md` (RF-39 to RF-67: tasks 1 to 6, every number
  with its file), `llm_negotiation/runs/rf15_rf61_factor_analysis/` (RF-8's analysis on RF-61's sessions, with a
  compact mapping), `llm_negotiation/docs/interim-report-draft.md` rewritten (task 7),
  `literature/paper-summaries/supervisor-meeting-talking-points-rf15-december.md` (task 8), README rows. The first
  version's files are unchanged except the draft, which is replaced (its first version is in git history).
- **Why:** issue #70's update of 2026-11-25 (add RF-39, RF-40 and the November meeting's work before the interim
  report), at the user's request of 2026-12-08.
- **Verified:** each number in the update was read from the report or file named beside it (README rows used only
  as a guide; corrections listed in the 11:30 entry); the draft and talking points take theirs from the two
  summaries. No code changed and no model was called; the analysis is the existing one with RF-10's settings.
- **Tests (11:49 UTC):** `test_repo_hygiene.py` and `test_avoidance_runs.py` (the tests that scan the whole package
  or count run folders, as in the first version): 88 collected, the run exited 0 (its summary line was lost from the
  background output; the count is from `--co`). The full suite was not run: no code changed.

### 2026-12-13 02:21 UTC - round 2 version

- The user closed round 2 after RF-72 ("ok I guess we should close round 2") and asked for the round 2 write-up, RF-13
  closed, and round 3 started. PRs #188, #191, #192, #194 and #196 merged into `main` first (the user's request).
- New `llm_negotiation/docs/round2-results.md`: round 2's Step 1 to Step 4 results, the full simulation, limits and
  cost (USD 5.2863 over 8,607 calls, from the ledger by experiment name), every number with its source file. No model
  call. README rows for RF-15, RF-13 (closed as not planned) and RF-20 (done) updated.

### 2026-12-14 04:36 UTC - backing out, added to the round 2 version

- The user asked whether any round 2 agent backed up until the other had passed ("I think that is the only way to
  resolve this conflict"), then asked for it in the write-up and the slides.
- New `llm_negotiation/runs/rf72_round2_passage_talk/analysis/backing_up.py` and its output `backing_up.md` (no model
  call): plans with `back_up_m`, real movement back along the corridor (at least 0.2 m) from the `plan_only` replays,
  RF-69's one-backer sessions (where, how far, stood clear, did the other come), RF-69's reasoning (word counts), and
  RF-49's corridor menu for comparison.
- `docs/round2-results.md`: a row in "In short", a "Backing out" part in section 3, two limits in section 7 (the
  outcome column `backed_up_*` counts diagonal sidesteps; the description can say "walking backwards" for a slow
  sidestep, `perceive.py` line 172), and a point in section 8 on offering backing out as a fixed option (the user's
  decision; not built).
- Findings: no first plan walks back in any run; with thinking off, someone walked back in at most 1 session a run;
  with thinking on (RF-69), in 67 of 128, 5 resolved. The one who backs out stays on the centre line (5 of 42 stood
  clear; 3 of those 5 resolved), or the other was waiting too.
- Tests (finished 05:25 UTC): `test_repo_hygiene.py`, 7 passed (48 min). No package code changed; the new script is an
  analysis script beside `where_they_wait.py`.
