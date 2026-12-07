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

## Open questions / risks
- **Few rows.** One source gives 34 sessions shown and 11 held out (22 rows), against RF-58's 82 and 28.
- **The majority baseline.** If most first plans go left, a keep-left rule can only match "always left"
  on held-out accuracy (as keep right did in RF-11 and RF-58). Its value is its content and its reference.

## Summary (fill in at the end)
