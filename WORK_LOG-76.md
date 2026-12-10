# Work Log — Issue #76: RF-20: round 2 (narrow passage), extract, test with earlier rules, verify

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/76
**Branch:** feat/76-rf20-round2-extract (cut from `origin/main` after PRs #184, #186 and #187 were merged)
**Started:** 2026-12-09 12:50 UTC

## Understanding the issue
RF-20 finishes round 2: extract the passage rules from round 2's resolved sessions (RF-11's method), translate them
(RF-12), screen each alone, verify them (RF-14), rerun RF-18 with rounds 1 and 2 together, and write the round 2
summary.

**The issue's prerequisite is not met.** It says that if the passage failed its resolution gate, that is recorded as a
Step 1 finding and only task 5 (the rule-set rerun with round 1's rules on the passage cases) is done. Both round 2
runs failed: RF-19 (#75) 0 of 32 first runs, RF-68 (#185) 7 of 32 (0.22, gate 0.50).

**The user's decision, 2026-12-09:** "help me merge the PRs and then start extract the rules from the 33 resolved
sessions." The 33 are RF-68's resolved sessions over all four repeats (7 in the first runs). This overrides the
prerequisite for task 1: the rules are extracted although the gate failed, and are read as what the agents did when
they did resolve the passage, not as round 2's answer. Recorded in the config (`gate.extract_if_failed`) and in the
report the extractor writes.

**This session does task 1 (extraction) only**, up to the paid run, which needs the user's approval and cap (pending
item 1). Tasks 2 to 6 follow in later sessions.

**Paid calls:** none until the user approves #76 and a cap is recorded in `CLAUDE.md`.

## Plan
1. The extractor skips a type that failed its gate, and pools only the first run of each cell (7 resolved here). Add
   two config options, leaving earlier configs exactly as they were (stored config unchanged when unset):
   - `gate.extract_if_failed`: one line, who decided and why; the type is extracted with gate status
     `fails_extracted_anyway`, the reason stored and reported.
   - `sessions.repeats: all`: every repeat pooled (no counterfactual pairs; the gate still reads the first runs); the
     held-out quarter drawn **by cell**, so no repeat of a held-out cell is shown to the extractor [my design choice:
     a split by session would show other repeats of a held-out cell, with the same factors, and flatter the score].
2. Config `configs/extraction/rf20_round2_passage.yaml`: RF-63's method (extract_v2, three runs of 15 sessions in full,
   held-out quarter, kept in 2 of 3, deepseek-flash thinking off), source RF-68's run, an encounter description of the
   passage and its two layouts.
3. Tests; mock rehearsal; cost estimate; ask the user for approval and a cap.
4. After approval: pricing check, balance, one run as a pilot, the rest, the report.

## Progress

### 2026-12-09 12:50 UTC — Merges; branch
- The user asked to merge the PRs. Merged #186 (RF-19) into main, retargeted #187 (RF-68) from RF-19's branch to main
  and merged it (so its `Closes #185` applied), then #184 (RF-15's summary). #184 conflicted with main in `README.md`
  (the RF-15 row beside the RF-19 and RF-68 rows); resolved on its branch by keeping #184's RF-15 row and main's RF-19
  and RF-68 rows (merge commit ba79f8247). Issues #75 and #185 closed by their PRs; #70 stays open.
- Branch `feat/76-rf20-round2-extract` from `origin/main`.

### 2026-12-09 13:02 UTC — Two extraction options; config; mock rehearsal
- `negsim/extraction/table.py`: `is_design_row` and `pooled_sessions` take `all_repeats`; `held_out_split` and
  `build_tables` take `by_cell`. `negsim/extraction/experiment.py`: `gate.extract_if_failed`, `sessions.repeats`,
  `STATUS_FAILS_EXTRACTED`; the gate is computed on the first runs whatever `sessions` says; both options are stored
  in `config.json` only when set; the report prints the reason. `docs/rule-extraction.md` sections 1 and 2.
- `--plan`: gate `fails_extracted_anyway` (7 of 32, threshold 0.5); main 24 sessions (48 rows), held out 9 (5 of the
  20 cells with a resolved session), failed 95; three runs of 15 sessions in full, 102k to 109k characters each
  (RF-63's 59k to 65k: the passage sessions have more decision points, 8.6 against round 1's fewer). Worst case
  USD 0.1508 (every reply at 8,000 tokens and a retry each).
- Earlier configs still plan (`round1_head_on`, `rf58`, `rf63`); `rf3_mock_rehearsal.yaml` fails as it did before the
  change (its mock source folder is not on disk).
- Mock rehearsal `runs_mock/rf20` (extract_rehearsal_v1): three runs completed, 2 rules each (one counted
  `protected_attribute`, as the mock plants it). The prompt reads right: the encounter description names the 0.80 m by
  4.0 m stretch and which person starts nearer in `asymmetric_1m_3m`.
- Tests: `tests/test_rf20_extraction.py` (new: earlier configs store what they did; the gate reads first runs and fails
  but the type is extracted; the held-out quarter is whole cells and never sampled; without the decision a failed type
  is still skipped; first runs only give 7; malformed options refused; a split by cell keeps repeats together).
  `test_rf58_extraction.py`'s list of configs allowed `extract_v2` gains `rf20_round2_passage.yaml`. Extraction tests:
  73 passed; `analysis/tests/test_extraction_tables.py`: 3 passed.
- **Estimate:** RF-58's extraction had prompts of the same size (33.6k to 37.1k tokens) and cost USD 0.0015 to 0.0065 a
  call off-peak (prompt cache after the first). Three runs: **about USD 0.01 to 0.02**; with a retry each (RF-11's first
  replies were all unreadable), up to about USD 0.04. Worst-case bound USD 0.151. **Recommended cap: USD 0.10**, as
  RF-58's and RF-63's.

### 2026-12-09 14:04 UTC — Approval; checks; extraction
- The user chose "Approve, cap USD 0.10 (Recommended)" for #76 only. Recorded in `CLAUDE.md` (pending item 1) and the
  config (commit 24cc2e002); a test checks the two agree.
- `ListAgents`: one peer session (`crowdsimulation-9b`, idle), told by message that this session runs the paid call.
- Pricing check (page read at 14:01 UTC): no change (`docs/pricing-check.md`; I first wrote 13:08 in the row, a guess,
  and corrected it from the clock). Balance **USD 8.70**.
- Pilot, `--limit 1` (14:02:23 to 14:02:47 UTC): run 1 completed, 4 rules (3 valid, 1 schema error: it read
  `other_stopped`, not a column a rule may read), USD 0.005920. The rules read sensibly (keep to your own right; the
  younger, unencumbered person gives way to an older or aided one), so the rest ran.
- Runs 2 and 3 (14:02:59 to 14:03:43 UTC): 5 rules (all valid), USD 0.004694; 8 rules (4 valid, 4 schema errors),
  USD 0.005607. **Total USD 0.016220** in 3 calls (the ledger agrees), fingerprint `bc19ba97…` on every call.
  Balance after: **USD 8.70** (two decimals). No reply needed a retry.
- `report.md`: 7 matched rules. Kept (found in 2 or 3 of 3):
  - keep to your own right through the stretch (`first_side`): held out 13/18 (0.72), the same as always "right";
  - give extra clearance (move further aside, slow to 0.3 to 1.0 m/s) to someone slower, older, with a cane, a
    suitcase or a phone (`first_slowed`): 12/18 (0.67) against 0.50;
  - no signal or speech in the silent condition (`signalled`): 18/18, as always "n/a" (true by design);
  - no stop or back-up on the first plan (`first_stopped`): 18/18, as always "no" (RF-68's first-plan finding).
  Unstable (1 of 3): who passes first (`passed_first`): the older or aided one, 15/18 (0.83) against 0.50; the one
  who reaches the stretch first, 15/18 (0.83); and a variant of keep right. Coin-flip cells: 28 of the 32 repeated.
- References as the extractor gave them (unchecked): mostly "no known source"; Fruin (Pedestrian Planning and Design),
  "Highway Code / conventional keep-left (or keep-right) walking custom", the Singapore Kindness Movement.

### 2026-12-09 14:42 UTC — Repo checks
- `test_repo_hygiene.py` and `test_llm.py`: 52 passed (37 min). Extraction tests (73) and
  `analysis/tests/test_extraction_tables.py` (3) passed earlier.

### 2026-12-09 15:38 UTC — Translation config, mock rehearsal, approval; paused for the day
- `configs/translation/rf20_round2_passage.yaml`: RF-64's config with the extraction `runs/rf20_round2_passage`, the
  four candidate rules, and its own experiment name `rf20_round2_passage_translation`. A first copy reused the
  extraction's name; the budget guard counts spend per experiment name, so the extraction's USD 0.0162 would have
  counted against the translation's cap. Screening scenario as RF-64's (the two-way flow) [design, kept so the runs
  compare; a passage crowd would suit round 2 better, a question for task 3's reading].
- `--plan`: 4 rules, 14.8k to 16.2k characters each, worst case **USD 0.0439**.
- Mock rehearsal `runs_mock/rf20_translation` (14:50 to 14:54 UTC): four translations; the identity check ran on the
  passage's Step 1 sessions and the crowd screen passed for the three the mock translated into rules.
- The user approved ("yes i approve") and chose **USD 0.05**, then paused: "Let's pause for today ... We will continue
  tomorrow". Recorded in `CLAUDE.md` (pending item 1) and the config; a test checks they agree. Translation, identity
  and RF-20 tests: 118 passed, 31 skipped; RF-20's 13 passed.
- **No paid call made.** Tomorrow: `ListAgents`, pricing check, balance, then `--client deepseek --confirm --limit 1`
  (one rule as a pilot), the rest, and the report.

### 2026-12-10 01:17 UTC — Resumed; waiting for off-peak
- The user: "ok now help me run it". `ListAgents`: no other session. 01:15 UTC on a Thursday is peak (01:00 to 04:00
  UTC); the approval says off-peak, so I asked: the user chose "Wait for 04:00 UTC (Recommended)". A one-shot reminder
  in this session resumes at 04:03 UTC (12:03 local): pricing check, balance, one rule as a pilot, the rest.

### 2026-12-10 04:14 UTC — Translation run (tasks 2 and 3), USD 0.0018
- The reminder fired at 04:03 UTC (off-peak). `ListAgents`: no other session. Pricing check at 04:04 UTC (fetch tool):
  no change; `date_checked` 2026-12-10 and its pin in `tests/test_llm.py` (45 passed); commit a89ffb1f1. Balance
  USD 8.69. `--plan`: worst case USD 0.0439, cap 0.05.
- Pilot (`--limit 1`, keep right): call 04:04:31 UTC, USD 0.0005, a valid rule (both sidestep 0.35 m right from 8.0 m
  in a passage under 1.0 m); identity and crowd ran. Then the other three, calls 04:07:43 to 04:07:53 UTC, checks done
  04:11:40 UTC. **4 calls, no retry, USD 0.0018** (cap 0.05). Balance after USD 8.69 (two decimals).
- Results (`runs/rf20_round2_passage_translation/translation_report.md`):
  - extra clearance (the older or aided one goes first, the other steps 0.4 m aside and slows to 0.6 m/s) **resolves
    22 of 24** of the extractor's sessions in ORCA (all it matched), against 0 for plain ORCA; reproduces 0.67;
  - keep right reproduces 0.67 but resolves 0: two 0.35 m sidesteps do not make room in a passage under 1.0 m;
  - no first stop lost its sidestep in translation: speed only, reproduces 0.38, resolves 0;
  - no signal is `not_expressible` (communication).
  - The two-way crowd screen never fired any rule (its corridor is wider than 1.0 m): "passed" is vacuous, as for
    RF-64's keep left. A passage crowd would be needed [open question for the user, task 5].
- Screening logs (392 MB) ignored as RF-64's (`.gitignore`); config, outcome and events tracked.

### 2026-12-10 04:53 UTC — Task 5 planned: the combined rerun, with a crowd at the passage
- The user: "let's rerun the combined test with round 1 and round 2 rules together, and yes the combined rerun can use
  a crowd at a narrow passage but not all of them, make it half of them so we can also compare". My reading: keep
  RF-67's five scenarios unchanged (the like-for-like comparison task 5 asks for) and add passage scenarios where
  round 2's rules fire (all three fire only under 1.0 m). Two findings put to the user:
  - the passage scenario (`corridor_to_bottleneck`) takes exactly two people, so a passage crowd is new code;
  - in the 0.8 m passage, round 1's keep left (up to 1.8 m; it fired in RF-67's passage) and round 2's keep right
    (under 1.0 m) say opposite things at the same priority, which the rule-set evaluation refuses.
- **The user's decisions:** "10 + 10, realistic + stress (Recommended)": a new scenario file (the old one unchanged), 10
  people from each end through the 0.8 m passage, once with realistic people and once with the stress crowd, beside
  RF-67's five; and "Test both ways (Recommended)": two combined arms, one where round 2's keep right wins under
  1.0 m, one where round 1's keep left wins.
- Left out, by my recommendation (stated to the user): round 2's no first stop (its sidestep was lost in translation)
  and no signal (not expressible), as RF-67 left out rules damaged in translation.

### 2026-12-10 05:37 UTC — Task 5: the passage crowd, the trial, and the two runs started
- `negsim/scenarios/passage_crowd.py` (type `passage_crowd`, new file; registered in `registry.py` and `__init__.py`)
  and `configs/scenarios/passage_crowd_v1.yaml`: round 2's passage (0.8 m by 4.0 m, approaches 1.75 m), the two-person
  scenario's walls and segment, with a column of 10 at each end. `corridor_to_bottleneck` is unchanged.
- **The clash, as the code sees it:** the rule set refuses two rules at one priority only within an encounter class.
  Keep left is `head_on`, round 2's rules `single_file_segment`, so the load refused only extra clearance against
  keep right (both 500). Keep left against keep right meets when a pair's class changes while a rule holds: only a
  strictly higher priority replaces the held rule (`rule-matching.md`, section 2). So the order decides whether a pair
  that met head-on in the approach keeps keep left at the mouth. Priorities [design]: extra clearance 520 (the
  specific rule) in both; keep right 510 over keep left 500 (`rf20_rounds_1_2.yaml`), keep left 515 over keep right
  510 (`rf20_rounds_1_2_keep_left_wins.yaml`, the combined arm on the four passage scenarios only, since round 2's
  rules never fire in the 1.75 m flows).
- **Trial** (runs_mock, 2 seeds): with the column packed 1 m apart, plain ORCA and every arm gridlocked on every seed
  (12 to 15 of 20 arrived under plain): more than the passage can carry. Layouts tried (3 seeds, plain against extra
  clearance): 3 m apart, plain gridlocked 3 of 3; 5 m apart, 1 of 3; 5 + 5 at 1 m, 2 of 3. **The user chose "10 + 10,
  5 m apart (Recommended)"**; approach 50 m, time limit 300 s (completed trial runs took 165 to 190 s). Gridlock
  counts will be reported beside the verdicts, which only count a new gridlock against a rule.
- Committed 52a5413f1, then both runs started at 05:35 UTC (1,200 and 160 runs, no model call). Tests: the new
  `tests/test_rf20_rounds_1_2.py` (14) and the scenario, rule-set, RF-67 and RF-68 tests pass (75 and 149).

### 2026-12-10 07:52 UTC — Task 5 done: the combined rerun, read and compared
- Both runs finished at about 07:45 UTC: 1,200 runs (`rf20_rounds_1_2`) and 160 (`rf20_rounds_1_2_keep_left_wins`),
  USD 0, no model call. Their console logs were written to the folder above the repo by mistake; moved to the
  session's scratchpad (not kept).
- RF-67's five scenarios reproduce exactly (every mean and gridlock count, plain, keep left, sidestep right and the
  reference; only ms per step differs).
- The passage crowd: every rule arm harms. Plain completes 16 of 30 realistic seeds and 8 of 10 stress; extra
  clearance 7 and 6 (and completes 4 and 2 seeds plain gridlocked on); every other arm, both combined orders
  included, completes none.
- The clash: round 2's two rules together log no cross-pair conflicts; with round 1's keep left, 41,371 (keep right
  wins) and 46,026 (keep left wins). Neither order completes a run; keep right winning is slightly less bad.
- Uncovered conflicts in the passage crowd: 1,475 (keep left alone) to 128 (rounds 1 and 2).
- Written up by hand in `llm_negotiation/runs/rf20_rounds_1_2/comparison.md`, with my reading marked as such: no
  extracted rule says "wait at the mouth", and ordering three or more people at one segment is out of the
  simulator's scope, so the crowd result says the rules don't scale to a stream.
- Left: task 4 (verify against published studies; should cover turn-taking at a single-file passage) and task 6
  (round 2 summary).

### 2026-12-10 10:32 UTC — Task 4 done: round 2 verified against published studies
- No model call. RF-14's procedure and grades; written up in
  `literature/rule-verification/evidence/rf20_round2_passage.md`; sources, search log and README of
  `literature/rule-verification/` updated; six cached copies `refs/rf20_*`.
- **References:**
  - extractor: 17, of which 3 name a source. "Highway Code" keep-left is misattributed: Singapore's code
    gives pedestrians no side. Fruin 1971 is real but its claim is unchecked. The Kindness Movement claim
    is partly verified: LTA's seniors guidance is for public transport, not paths.
  - debriefs: 0 of 256 name a source. Two debriefs state wrong Singapore rules: "drive on the right", and
    walking on the right where there is no footway.
- **Grades:**
  - extra clearance: Partly supported. The young give way to the old and slow more (Rapos 2021), also at
    a 90 cm aperture (Holloway 2024, a thesis, abstract only); no evidence for the cane, suitcase or phone.
  - keep right: No evidence, leaning to Contradicted (ACME 2026; at this width people take turns, Kretz
    2006 and Helbing).
  - no first stop: Partly supported (indirect).
  - no signal: not graded.
  - the unkept "older passes first": Partly supported, for the record.
- **Promotion:** none. No rule both is supported and helps in RF-18.
- Left: task 6 (the round 2 summary), then the PR.

## Open questions / risks
- **The gate failed**: rules extracted from 33 resolved sessions of 128 describe the minority of meetings that
  resolved; the extractor also sees the 95 failed sessions, counted, so a rule can say where it does not hold.
- **Position and person are confounded** (RF-68's report): p1 is always the west walker, and the nearer one in
  `asymmetric_1m_3m`. A rule "p1 goes first" and "the nearer one goes first" cannot be told apart in the symmetric
  layout's few resolved sessions.
- **The passage crowd is near its capacity**: plain ORCA itself gridlocks on 14 of 30 seeds, and the simulator
  does not order three or more people at one segment (`rule-matching.md`, section 7). The crowd verdicts say the rules
  don't scale to a stream; they don't say the rules are wrong for two people.
- **The best human evidence for round 2 is a thesis read as an abstract** (Holloway 2024, embargoed until 2027-08-28).

## Summary: round 2 (task 6)

Round 2 is the narrow passage: 0.8 m wide and 4 m long, too narrow for two people side by side. Steps 1 to 4 of
track #55 ran in RF-19 (#75), RF-68 (#185) and RF-20 (#76).

### Step 1: can the agents resolve it? **No, not reliably.**
- **RF-19, face to face inside the stretch:** 0 of 128 sessions resolved
  (`llm_negotiation/runs/rf19_round2_passage_screening/comparison_report.md`).
- **RF-68, met from the stretch's two ends:** 7 of 32 first runs resolved (0.22, 95% CI 0.11 to 0.39) against a
  gate of 0.50; 33 of 128 sessions overall
  (`llm_negotiation/runs/rf68_round2_passage_from_ends/comparison_report.md`, section 2).
- **What goes wrong:**
  - The model reads the passage as one two people can share: 236 of 256 first plans step aside and keep walking,
    and none stops without moving aside.
  - What resolves comes later, from someone stopping.
  - Where one walker starts nearer the stretch, the nearer one passed first in 16 of 17 resolved sessions.
- **Round 1, for comparison:** the head-on corridor on the same set-up resolved 232 of 256 (RF-61).

### Step 2: the rules (RF-20, from the 33 resolved sessions, by the user's decision)

| Rule | Runs | Held out (baseline) | Translation: reproduces / resolves its sessions | RF-18 of record | Grade |
| --- | --- | --- | --- | --- | --- |
| Extra clearance for someone older, slower, or with a cane, suitcase or phone (`645ea73d35`) | 2 of 3 | 0.67 (0.50) | 0.67 / **22 of 24** | harms | **Partly supported** |
| Keep to your own right through the stretch (`00c3ff905c`) | 2 of 3 | 0.72 (0.72) | 0.67 / 0 of 24 | harms | **No evidence**, leaning to Contradicted |
| No stop or back-up in the first plan (`9bbc4b7bd9`) | 2 of 3 | 1.00 (1.00) | 0.38 / 0 of 24 (sidestep lost) | not run | **Partly supported** (indirect) |
| No signal in the silent condition (`a47cdbdbf9`) | 3 of 3 | 1.00 (1.00) | not expressible | – | not graded (restates the design) |
| Who passes first: the older or aided one, or the one nearer the stretch (not kept) | 1 of 3 | 0.83 (0.50) | – | – | Partly supported (age only), for the record |

Sources:
- extraction: `llm_negotiation/runs/rf20_round2_passage/report.md`;
- translation: `llm_negotiation/runs/rf20_round2_passage_translation/translation_report.md`;
- RF-18: `llm_negotiation/runs/rf20_rounds_1_2/comparison.md`;
- grades: `literature/rule-verification/evidence/rf20_round2_passage.md`.

**References:**
- the extractor's: 0 of 17 check out as sources;
- the agents' debriefs: no source in 256.

**Promoted: none.** No rule is both supported and helpful in RF-18.

### Step 4: the factors that matter
- **The suitcase is the only factor to survive Holm's correction** (RF-68, section 4). When person 1 pulls a large
  suitcase, 4 of 64 sessions resolve against 29 of 64 (OR 0.07, 95% CI 0.02 to 0.23, Holm p 0.001), because both
  give way and wait.
- **Who passes first follows position, not a factor:** the walker nearer the stretch.
- **Every other factor moves resolution by 5 sessions of 64 or fewer.**
- **The extraction puts age and aids first** (extra clearance; who passes first). That matches the one human
  result that fits round 2 best: at a 90 cm aperture the young give way to the old (Holloway 2024, abstract).

### Against round 1

| | Round 1 (head-on corridor, 1.75 m) | Round 2 (passage, 0.8 m) |
| --- | --- | --- |
| Step 1 gate | passes (RF-61: 232 of 256) | fails (RF-68: 7 of 32 first runs) |
| Kept rules in RF-18 (of record) | keep left harms; sidestep right a trade-off (RF-67) | both judged rules harm (task 5) |
| Grades | keep left, sidestep right: Partly supported (RF-63, RF-60) | extra clearance Partly supported; keep right No evidence |
| References that check out | 0 of 27 (RF-14) | 0 of 17 |
| What the rules miss | the side people keep (convention) | waiting and taking turns (Helbing 2013; Kretz 2006) |

**Combining the rounds** (task 5):
- RF-67's five scenarios reproduce exactly.
- In a crowd at the passage, every rule set gridlocks more than plain ORCA. Plain gets everyone through on 16 of
  30 seeds; extra clearance on 7; everything else on none.
- Round 1's keep left and round 2's keep right clash: 41,371 cross-pair conflicts, and neither order helps.
- Uncovered conflicts fall from 1,475 to 128.

### Cost against the caps

| Run | Spent (ledger) | Cap |
| --- | --- | --- |
| RF-19 screening (#75) | USD 0.0859 | USD 0.50 |
| RF-68 run (#185) | USD 0.2666 | USD 0.50 |
| RF-20 extraction (#76) | USD 0.0162 | USD 0.10 |
| RF-20 translation (#76) | USD 0.0018 | USD 0.05 |
| RF-20 tasks 4 and 5 | USD 0 (no model call) | – |
| **Round 2** | **USD 0.3705** | |

The balance is USD 8.69 (CLAUDE.md, Budget).

### What changed in this issue, and how it was checked
- **Code:**
  - two extraction options (`gate.extract_if_failed`; `sessions.repeats: all`, with the held-out quarter split
    by cell);
  - a new crowd scenario, `passage_crowd` (`negsim/scenarios/passage_crowd.py`), registered beside the existing
    ones, which are unchanged.
- **Configs:** extraction, translation, and two rule-set evaluations (both orders of the clash).
- **Tests:** RF-20's extraction tests, `tests/test_rf20_rounds_1_2.py` (14), and the scenario tests (75).
  - Earlier configs keep their exact case and run counts, and the two-person passage is unchanged (tested).
  - Before the PR (2026-12-10, 11:07 to 11:42 UTC), the repo hygiene, pricing and RF-20 tests passed: 79 in
    35 minutes, with the combined runs' result files committed.
- **Results:** the reports listed above, the evidence file and its sources (`refs/rf20_*`).

### What is not done
- Nothing on the issue's task list.
- **Outside it:** the talk or non-verbal condition on the passage, or thinking mode on, which might let the agents
  take turns. Each needs its own approval and cap.
