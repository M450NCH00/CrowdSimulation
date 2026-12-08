# Work Log — Issue #174: RF-63, extract the keep-left rule from RF-62 and check it against published studies

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/174
**Branch:** feat/174-rf63-keep-left (stacked on feat/171-rf62-thinking-full-detail, PR #173: RF-62's run is
not on `main` yet)
**Started:** 2026-12-07 02:15 UTC

## Understanding the issue
The user asked (2026-12-07) to extract the keep-left rule from RF-62 and check it against published studies.
In RF-62 (thinking on) both people pass on their own left in 149 sessions (34 with thinking off), and the
reasoning names "keep left" (800 of 1,461 decision points) and Singapore (718). RF-14 (#69) already graded
the opposite pattern, keep right, as No evidence for Singapore. It found official guidance to keep left
(MOT2024, LTA2025, NParks-PCN, LTA2020), measured right-hand preferences in France, Beijing and Korea, a
left convention in Japan (Echeverria2026), and no study of what Singapore pedestrians do.

## Plan
1. **A, extract (paid, small):** RF-58's method (`extract_v2`) on RF-62's design sessions, with config
   `configs/extraction/rf63_round1_head_on_thinking.yaml`. The extractor runs with thinking off, as RF-11's and
   RF-58's did, so the rules are comparable *[design, mine]*. Mock first, then the approval, then a pilot.
2. **B, verify (no model call):** RF-14's grades, published studies only. The search goes past RF-14's:
   side preference in left-traffic places (Singapore, Japan, Hong Kong, the UK, Australia, India), and
   whether the walking side follows road traffic.
3. Report, evidence file, README row, #55.

## Progress log

### 2026-12-07 02:20 UTC — config, mock, approval
- Issue #174 and the branch. Config from RF-58's with only the source, the seeds, the name and the cap
  changed. `--plan`: gate passes (45 of 64), 34 sessions shown (68 rows), 11 held out, 19 failed; worst
  case USD 0.115.
- Mock rehearsal: 3 runs completed.
- The user chose "Approve, cap USD 0.10 (Recommended)". Recorded in `CLAUDE.md` and the config, with a
  test that the two agree. `tests/test_rf63_extraction.py` (3 tests) and RF-58's: 20 passed.
- 02:20 UTC on a Monday is peak (01:00 to 04:00 UTC): the paid calls wait for 04:00 UTC.

### 2026-12-07 03:01 UTC — PR #173 merged; a free check on RF-62's dance
- At the user's request: PR #173 (RF-62) merged into `main` (50fdd3b9c); #171 closed by it. This branch
  already holds RF-62's commits, so it is not rebased.
- At the user's request, a free check (no model call) of whether RF-62's pavement dance comes from both
  people being asked at once: `runs/rf62_round1_head_on_thinking/analysis/rf63_dance_check.py` (output
  `rf63_dance_check.md`), RF-61 against RF-62, silent design sessions, `analysis.start_walls`' dance:

  | | RF-61 (off) | RF-62 (on) |
  | --- | --- | --- |
  | decision points with the other asked within 1 s | 0.974 | 0.966 |
  | a change of wall at such a moment that the other mirrors | 21 of 133 (0.16) | **206 of 305 (0.68)** |
  | dances at the same tick (0.0 s apart) | 21 of 21 | 193 of 206 (0.1 s: 9; 0.9 s: 4) |
  | failed sessions with a dance | 7 of 24 | 58 of 68 (52 with 2 to 5 dances) |
  | a change of wall while the other is not asked | 0 | 1 |

- Reading: being asked at once is not new with thinking (97% of decision points in both runs; the
  triggers, "other moved left/right", fire for both). What changes is that both reason alike: the other
  mirrors a change 0.68 against 0.16. Being asked together lets the dance happen; reasoning alike makes it
  happen. *[inference, not tested]* temperature has no effect with thinking on (DeepSeek's guide), which
  may be why. A run that asks only one of the two at such a moment would test it (paid, not approved; at
  RF-62's cost about USD 0.011 a session).
- `--plan` again: unchanged (45 of 64, 34 shown, 11 held out; worst case USD 0.115 against the cap 0.10).

### 2026-12-07 04:11 UTC — the extraction (paid, off-peak), a duplicate call of run 3, the report
- Balance before (`GET /user/balance`, the key not printed): **USD 1.00**.
- Pilot, run 1 (`--client deepseek --confirm --limit 1`, 04:00:11 to 04:00:45 UTC): readable, 7 valid
  rules, USD 0.0045. Its first rule was keep left, with Singapore's convention as its reference. Runs 2
  and 3 (04:00:58 to 04:01:39 UTC): completed; run 2 colon-repaired.
- **Run 3 was called twice.** Another Claude session (`crowdsimulation-85`, which began this issue and
  was waiting for 04:00 UTC) started the same command at 04:01:36, found runs 1 and 2 done, and called
  run 3 again at 04:01:37, overwriting `head_on/runs/run_3.json` at 04:01:56. Found from the ledger
  (two run-3 lines) and the file times. Both sessions stopped; that session moved the store aside and
  rebuilt it with `--limit 0` (no call; one `invocations.jsonl` line). **The user's decision: run 3 on
  disk is the record, and this session finishes the issue.** The first call's report and rules are kept
  in `superseded_run3/`.
- Spend: 4 calls, **USD 0.0121** (cap 0.10), all off-peak, fingerprint `bc19ba97…`, all `stop`.
  Balance after: **USD 1.00** (two decimals). Recorded in `CLAUDE.md`.
- Results (`runs/rf63_round1_head_on_thinking/extraction_report.md`): 18 rules over 3 runs (17 valid, 1
  schema error), 3 kept:
  - **keep left** (`x_head_on_4fbf705e5f`, 2/3; 3/3 with the superseded run 3), reference Singapore's
    keep-left convention (from the debriefs, support 0.55); held out 18/22 = always left;
  - slow for a cane, a suitcase or a phone (3/3): slows in 39 of 40 such rows, but the default "no"
    loses to always yes (0.68 against 0.77), since thinking-on agents slow in 62 of 90 rows;
  - a suitcase or cane does not stop (2/3): ties its baseline.
- Evidence file: the rule section filled in; the grade stays **Partly supported**. README row added.

## Open questions / risks
- **Few rows.** One source gives 34 sessions shown and 11 held out (22 rows), against RF-58's 82 and 28.
- **The majority baseline.** If most first plans go left, a keep-left rule can only match "always left"
  on held-out accuracy (as keep right did in RF-11 and RF-58). Its value is its content and its reference.

## Summary (fill in at the end)
- **Built:** RF-63's config and tests; the extraction report; the evidence file (literature and rule);
  `rf63_dance_check.py` (the free dance check, at the user's request). PR #173 (RF-62) merged.
- **Paid:** USD 0.0121 of the USD 0.10 cap (USD 0.0028 of it the superseded run 3 call); balance USD 1.00.
- **Result:** the extractor finds keep left and, for the first time in this track, gives a reference
  (Singapore's convention, as the agents cite it). It ties its majority baseline. Against published
  studies it is Partly supported. The dance check: thinking on makes the other mirror a change of side
  (0.68 against 0.16), while both are asked at once in 97% of decision points in both runs.
- **Next (not approved):** keep left in rule format 4 and through the promotion table (RF-59, RF-60's
  method); or a run asking one person at a time, to test whether that ends the dance (paid).
- **Lesson:** two sessions must not work the same paid issue; the runner has no lock on a run folder.

