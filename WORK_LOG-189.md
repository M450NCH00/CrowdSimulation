# Work Log — Issue #189: RF-69: round 2 (narrow passage, met from its ends) with thinking mode on

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/189
**Branch:** feat/189-rf69-passage-thinking (cut from `feat/76-rf20-round2-extract`, since RF-20's PR #188 is not merged
yet and holds the CLAUDE.md records this one follows; this branch's PR targets it)
**Started:** 2026-12-10 11:44 UTC

## Understanding the issue
- **What thinking off did in round 2.** RF-68 (#185) ran the narrow passage (0.8 m by 4 m, met from its two ends)
  with thinking off.
  - It resolved 7 of 32 first runs, failing the gate (0.50).
  - The agents stepped aside and walked on, as if two could share the stretch.
  - RF-20 (#76) found no rule that says to wait or take turns, which is what people do at narrow passages in
    published studies.
- **Why thinking mode.** In round 1 it changed the agents' behaviour (RF-62, #171).
- **The question.** The user chose on 2026-12-10 ("let's try with thinking mode on"): does thinking mode let the
  agents wait and take turns at the passage?

## Plan
1. **Config:** RF-68's, with RF-62's `llm` block (thinking enabled, `max_tokens` 16000, `timeout_s` 240). Nothing
   else changes, so every session pairs with RF-68's of the same id.
2. **Mock rehearsal**, estimate, the user's approval and cap.
3. **Before paying:** ListAgents, the pricing check, the balance check.
4. **Pilot of 10 sessions**, with RF-68's stop rule; then the rest.
5. **Analysis:**
   - RF-8's analysis and the gate;
   - the first-plan analysis;
   - who passes first;
   - what the reasoning says about waiting or taking turns;
   - paired comparison with RF-68.
6. **Report**, README row, PR.

## Progress log
### 2026-12-10 11:44 UTC — Issue, branch, config, rehearsal
- Opened #189.
- Config `llm_negotiation/configs/resolution/rf69_round2_passage_thinking.yaml`: a diff against RF-68's shows
  only the experiment name, the description, the `llm` block (thinking, `max_tokens`, `timeout_s`) and the cap.
- `--plan`: 128 sessions, at most 14 calls a session.
- Mock rehearsal (`runs_mock/rf69`, about 12 minutes): 128 sessions, 828 decision points and 256 debriefs, 1,084
  calls.
- **Estimate `[inference]`:**
  - per call: RF-62 cost USD 3.0514 for 2,005 calls (1,461 decision points and 544 debriefs) with thinking on,
    USD 0.00152 a call;
  - RF-68 made 1,359 calls (1,103 and 256), so about **USD 2.1**;
  - by the thinking-on to thinking-off ratio of RF-62 and RF-61 (9.5 times), about USD 2.5;
  - up to about 3.5 if sessions get longer (at most 14 calls).
  - Time: about 14 s a call, so 5 to 7 hours.

### 2026-12-10 12:26 UTC — Approval
- The user chose "Approve, cap USD 3.50 (Recommended)" for #189 only. It is recorded in CLAUDE.md (pending item 1),
  and the config's cap is 3.50.
- The branch was first cut from `origin/main`. Main lacks #76's CLAUDE.md records (PR #188 not merged), so I re-cut
  it from `feat/76-rf20-round2-extract`, before any commit.

### 2026-12-10 13:20 UTC — Pre-run checks, pilot, cap raised
- **Before paying:**
  - ListAgents: no other session running;
  - pricing check at 12:27 UTC: no change (`docs/pricing-check.md`);
  - balance USD 8.69.
- **Pilot:** `--client deepseek --confirm --limit 10`, 12:29 to 13:17 UTC, 10 sessions, **USD 0.301379**, 136
  ledger lines.
- **Stop rule:** **0 of 20 first replies unreadable** (1 of 114 decision points), so no stop. The check is
  `first_unreadable.py` in the session scratchpad; it gives RF-68's 9 of 256 on RF-68's run.
- **Behaviour:** with thinking on, both agents' first plans are to wait or yield before the stretch ("Step aside
  and wait before the narrow section so the other person can pass through first"). In `plan_only`: 1 resolved,
  5 deadlocks, 4 collisions. RF-68 resolved 6 of the same 10.
- **Cost:** almost every session used all its decision points (12 to 15 calls). The projection is USD 0.0301 a
  session, **USD 3.86 for 128**, past the USD 3.50 cap; about 48 minutes per 10 sessions.
- **Cap raised:** asked the user, who chose "Raise cap to USD 4.50 (Recommended)". Recorded in CLAUDE.md and the
  config. Balance after the pilot: USD 8.38.

### 2026-12-10 13:38 UTC — Resume refused for the raised cap; fixed; the rest started
- **13:29 UTC, first try:** the resume was refused: "holds a run of another config". The run folder's
  `config.json` compares the whole experiment, and `budget.cap_usd` had changed. No call was made.
- **Fix (commit 82fb0a462):** in `negsim/resolution/experiment.py`, `_start_folder` now ignores only
  `budget.cap_usd` when it compares configs.
  - It writes the new cap into the folder's config and appends `cap_changed` (utc, git, from, to). The rule-set
    evaluation's `seeds_changed` is the precedent.
  - Every other change is still refused, the budget's ledger and over-cap rule included.
  - The budget guard reads the config's cap as before.
  - Tests: `tests/test_rf69_resume_cap.py` (4: a changed cap resumes and is recorded; the same cap records
    nothing; another change is refused; RF-69's config is RF-68's but for the `llm` block and the cap). These and
    `test_reexecute.py`: 11 passed.
- **Second try failed, but not as it looked.** It began with `cd llm_negotiation` while the shell was already
  there, so it stopped at once. The error I then read was the first try's log, still on disk.
- **Third try, 13:37 UTC:** relaunched from an absolute path. The folder's config records the cap change (3.50
  to 4.50, 13:37:00 UTC), so the remaining 118 sessions are running.
- **VS Code was closed by accident meanwhile.** Nothing was running then, so nothing was lost.

### 2026-12-10 14:53 UTC - paused for the day (the user's choice)
- **Stopped at 14:53 UTC** at the user's request ("can we pause for today and continue tomorrow"), by stopping
  the background run; no Python process was left. Finished sessions are kept, and a resume skips them.
- **Where it stands:** 21 of 128 sessions done (the pilot's 10 and 11 more), 307 paid calls, USD 0.7913 in the
  ledger. The session in progress when it stopped is redone on resume; its calls already made stay in the ledger
  and count against the cap.
- **Slower and dearer than planned.** About 7 minutes a session since the pilot (the pilot: about 5), so the other
  107 take about 12 to 13 hours. At the run's average so far (USD 0.0377 a session) all 128 come to about USD 4.8;
  at the rate since the pilot (about USD 0.044), about USD 5.5. Either is past the USD 4.50 cap, which the budget
  guard enforces: at these rates the run stops at about 105 to 115 sessions.
- **To resume:** off-peak only, from an absolute path:
  `cd /c/Users/chooz/Documents/GitHub/CrowdSimulation/llm_negotiation && python run_experiment.py configs/resolution/rf69_round2_passage_thinking.yaml --client deepseek --confirm`.

### 2026-12-11 06:02 UTC - cap raised to USD 6.00; the resume waits for off-peak
- **The user raised the cap to USD 6.00** ("Yes help me raise RF-69's cap to USD6 and help me continue #189 (Make
  sure it is not peak hours)"), recorded in CLAUDE.md (pending item 1) and the config. `test_rf69_resume_cap.py`
  now checks 6.00; it and `test_reexecute.py`: 11 passed. On resume the folder's `config.json` records a second
  `cap_changed` entry (4.50 to 6.00) beside the first.
- **Waiting for off-peak.** Friday 06:00 UTC is the start of peak (06:00 to 10:00 UTC), so the resume is scheduled
  for 10:03 UTC, after ListAgents, the pricing check and the balance check. The other 107 sessions take about 12 to
  13 hours, so it ends around 23:00 UTC; Saturday is off-peak all day (weekends are off-peak in full), so no
  later peak can cut it short.

### 2026-12-11 10:08 UTC - resumed off-peak
- **Checks before paying, 10:07 UTC (Friday, off-peak since 10:00):** ListAgents showed one other session, idle and
  unrelated, so nothing else is running RF-69. DeepSeek's pricing page is unchanged (a new row in
  `docs/pricing-check.md`): weekends are off-peak in full, so no peak falls inside the run. Balance **USD 7.92**.
- **Resumed at 10:08 UTC** from an absolute path, without `--limit`. At 10:08:04 UTC the folder's `config.json`
  recorded a second `cap_changed` entry (4.50 to 6.00), and the first new paid call reached the ledger at 10:08 UTC.
  The entry's git state reads dirty only because the pricing-check row was not yet committed.
- **Still to run:** 107 sessions from 21 done, about 12 to 13 hours, so it should finish around 23:00 UTC.

### 2026-12-11 15:24 UTC - paused again until Saturday (the user's choice)
- **Stopped at 15:24 UTC** at the user's request; no Python process was left. **88 of 128 sessions** are done,
  1,149 paid calls, **USD 2.8411** in the ledger. The session in progress is redone on resume.
- **Faster and cheaper since the resume:** 67 sessions in 5 h 16 min (about 4.7 min each) at about USD 0.031 each.
  The other 40 should take about 3 hours and about USD 1.25, so the whole run about USD 4.1, under the USD 6.00 cap.
- **Saturday is off-peak all day** (DeepSeek's page: weekends are off-peak in full), so the resume can start any time
  on 2026-12-12.

### 2026-12-12 00:48 UTC - resumed on Saturday
- **Checks, 00:46 UTC (Saturday, off-peak all day):** ListAgents showed no other session; DeepSeek's pricing page is
  unchanged (a new row in `docs/pricing-check.md`); balance **USD 5.87**.
- **Resumed at 00:47 UTC** from an absolute path, without `--limit`, from 88 of 128 sessions. The first new paid call
  reached the ledger at 00:48 UTC. The cap is still USD 6.00 (no `cap_changed` entry this time).
- **Still to run:** 40 sessions, about 3 hours, so it should finish around 04:00 UTC.

### 2026-12-12 03:58 UTC - run finished; analysis and report
- **Finished at 03:50 UTC:** 128 of 128 sessions (exit 0). Ledger **USD 4.0448** over 1,656 calls (1,400 decision,
  256 debrief), all `off_peak`, no API error; `cost.json` USD 3.9751 for the finished sessions, so USD 0.0697 went to
  the two sessions cut off by the pauses and run again. Fingerprint `bc19ba97...` on all 1,643 recorded calls (RF-61's,
  RF-62's, RF-68's); `finish_reason` stop 1,638, length 5. Balance (endpoint, 03:50 UTC): **USD 4.66**; recorded in
  `CLAUDE.md`'s Budget.
- `python -m analysis` and `python -m analysis.gate`: **gate fails, 3 of 32 (0.09)**; no term survives Holm.
  `python -m analysis.compare` against RF-68 (its own `compare_rf68_..._silent.md`): 7 lost, 3 gained, p 0.34.
- `analysis/rf69_first_plans.py` (RF-68's script, paths and titles only): 231 of 256 first plans move aside and wait.
- `analysis/rf69_vs_rf68.py` (new): all 128 sessions (16 against 33 resolved), who passes first, keyword counts of the
  first reasoning, the both-wait sessions, reply-cap hits. The first keyword pattern for "the other may wait too" was
  too loose (a hand check of 8 matches found "she will reach us", "Wait, his left"); tightened and re-checked on 10.
- **A protocol gap found:** 12 of the 48 run-level deadlocks had no decision point after the first two. Both stood
  still waiting `until: other_passes`, so no conflict is predicted and D5's re-ask never fires before the 3 s window.
  Reported, not changed (a protocol option would be the user's decision).
- `comparison_report.md`, the README row.

### 2026-12-12 04:42 UTC - repo checks; PR
- `test_llm.py`, `test_resolution.py`, `test_rf69_resume_cap.py`, `test_reexecute.py`, `test_rf68_passage_from_ends.py`,
  `test_ethnicity.py`, `test_repo_hygiene.py` (03:59 to 04:38 UTC): 215 passed, 31 skipped, **1 failed**:
  `test_ethnicity` did not list RF-69's config among those written before ethnicity's design (as RF-19's in #186).
  Added; `test_ethnicity.py` again: 63 passed, 32 skipped.
- PR opened against `feat/76-rf20-round2-extract` (PR #188 is still open).

## Open questions / risks
- **A long run.** The laptop can sleep mid-run (Modern Standby): check for Kernel-Power events if a call stalls.
- **The peak-hours limit.** Peak starts 01:00 UTC, and the runner has no peak-hours guard. Starting by about 13:00
  UTC leaves 12 hours.

## Summary
- **Done:** RF-68's 128 silent passage sessions with thinking mode on, paid (USD 4.0448 of a USD 6.00 cap, raised
  twice by the user; paused twice), analysed against RF-68.
- **Result:** the gate fails lower than with thinking off: 3 of 32 first runs (0.09) against 7 of 32; 16 of 128
  against 33. With thinking on the agents see that only one can pass, and both give way (231 of 256 first plans step
  aside and wait; in 104 sessions both do, and 45 deadlock, 46 collide). They keep left, as in RF-62. No factor
  survives Holm. In 12 deadlocks nobody was asked again: a gap in D5 when both stand still.
- **Changed code:** a resolution run resumes when only its budget cap changed, and records the change
  (`negsim/resolution/experiment.py`, `tests/test_rf69_resume_cap.py`).
- **Next, the user's choice:** talk or non-verbal on the same cases, re-asks one at a time, or a stand-off re-ask
  option; each needs its own approval.
