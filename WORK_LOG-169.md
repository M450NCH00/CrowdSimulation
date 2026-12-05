# Work Log — Issue #169: RF-61, full detail out to 10 m: llm_view_v2 on RF-57 run 1's silent sessions, thinking off

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/169
**Branch:** feat/169-rf61-full-detail-10m (cut from `origin/main` at 7832ad94c, PR #163's merge)
**Started:** 2026-12-05 03:47 UTC

## Understanding the issue
The user asked (2026-12-05) where D2's "one short line from 5 to 10 m" came from. Answer, from
`docs/resolution.md` (D2, D12) and `docs/parameters.md` (section 8.1):

- the **10 m** seeing range and the **75°** cone are Moussaïd, Helbing & Theraulaz 2011's model
  parameters (dmax, φ), fitted to corridor experiments;
- the **5 m** detail range is Rio, Dachner & Warren 2018, abstract only: a neighbour's *influence*
  decays to zero by 5 m, measured while walking *with* a virtual crowd;
- **one short line from 5 to 10 m** has no source. It was a design choice of D2 (2026-10-22,
  commit `1def3cc8e`, issue #72).

In round 1's head-on case every decision point is 5.0 to 9.8 m away, so no agent was ever given a
full line. `resolve_v3`, `resolve_v4` and `resolve_v12` each put one part back on the short line;
`resolve_v12`'s alone took the resolved share from 163 to 206 of 256 (RF-55).

The user then decided (2026-12-05) to split the next paid work into two steps: first the fuller
description with thinking off (this issue), then thinking mode (RF-53's full stage 2, #144) on
whichever description wins, each with its own approval and cap.

## Plan
1. `configs/resolution/llm_view_v2.yaml`: `llm_view_v1.yaml` word for word except
   `detail_range_m: 10.0`. *[design, the assistant's: reuse the existing full line rather than new
   wording, so no template and no code change; a template change would be a second variable.]*
2. Config `rf61_round1_head_on_full_detail.yaml`: RF-57 run 1's config with only the name, the
   description, `llm_view` and a placeholder cap (USD 0.01) changed. *[design, the assistant's: RF-57
   run 1 is the current set-up (RF-58 extracted from it, 228/256 resolved); RF-55 is the same 272
   sessions with the old assertiveness lines.]*
3. Tests: `llm_view_v1` unchanged (hash pinned) and still the default; v2 differs by one line; the
   full line replaces the short one between 5 and 10 m and nothing else changes; the config and its
   sessions are RF-57 run 1's; no earlier config uses v2.
4. Docs: `parameters.md` and `resolution.md` say what v2 changes and that the 10 m detail range is a
   design choice.
5. Mock rehearsal, cost estimate, then ask the user for the approval and cap. No paid call before.

## Progress log

### 2026-12-05 03:53 UTC — llm_view_v2, the config and tests
- What I did:
  - Created issue #169 and the branch from `origin/main`.
  - `llm_view_v2.yaml` (one value changed, tagged `[design]`); `rf61_round1_head_on_full_detail.yaml`.
    `--plan`: 272 silent sessions, the same worst-case figure as RF-57 run 1 (USD 41.60: the preview's
    worst case does not depend on the detail range).
  - `tests/test_rf61_full_detail.py` (9 tests). Enumerations updated with a note:
    `test_ethnicity.py` (the skip list: `llm_view_v2.yaml` and the new config) and
    `test_rf57_trait_words.py` (RF-61 uses `resolve_factors_v3` too).
- Result: `test_rf61_full_detail.py`, `test_rf57_trait_words.py`, `test_rf55_short_moved.py`,
  `test_perceive.py` and `test_ethnicity.py`: 183 passed, 27 skipped (3 min 8 s).
- Found: the perceiver uses the detail range only to label each person `full` or `short`; the
  changes since the last look, speed and closing speed are worked out for everyone in view
  already. So under the same replies, v1 and v2 give the same encounter, the same decision
  times and the same view records except the label (tested).
- Next: the mock rehearsal for the cost estimate.

### 2026-12-05 04:19 UTC — mock rehearsal, the cost estimate, the balance
- What I did: ran all 272 sessions on the mock (`runs_mock/rf61`, ignored by git) and compared them
  with RF-57 run 1's mock (`runs_mock/rf57`) and paid run, with a scratch script (not committed).
- Result:
  - The mock completed 272 of 272 sessions, with the same 1,782 decision points and 2,173 sends as RF-57's
    mock (its replies do not read the description). People in view described by a short line:
    1,127 under RF-57's mock, **0** under RF-61's.
  - The user message grows by 72 characters a decision point on average (about 114 for one with a
    short line before), about 18 to 28 tokens, all cache misses (the fixed system text is unchanged).
  - RF-57 run 1 (paid): 1,424 decision sends, 1,081 of its 1,363 decision points with a short line,
    on average 353 cache-miss, 775 cache-hit and 158 output tokens a send, USD 0.3208 off-peak.
    The extra words add about 6% to its cache-miss tokens, so at RF-57's behaviour the run costs
    about **USD 0.33 to 0.35** off-peak `[inference]`; the agents may well ask again more or less
    often than RF-57's (RF-55 against RF-40 did), so **USD 0.30 to 0.45** is the range given.
  - Example decision 2 at 7.4 m: the short line "walking in the opposite direction to you, drifting
    to your right by 18°" becomes the full line with the speed (1.19 m/s), "the distance between you
    is shrinking", the body width (0.70 m: the suitcase) and every change ("slowed down, moved over
    to your right and changed direction" in place of only "moved over to your right").
  - Balance (`GET /user/balance`, the key not printed): **USD 4.24** (as after RF-59).
- Next: ask the user for the approval and cap; no paid call before it is recorded in `CLAUDE.md`.

### 2026-12-05 04:44 UTC — approval, cap and the pilot (20 sessions, paid, off-peak)
- The user chose "Approve, cap USD 0.60 (Recommended)". Recorded in `CLAUDE.md` (pending sign-offs,
  item 1) and the config, with a test that the two agree (commit `e63c61e9c`). `main`'s `CLAUDE.md`
  does not yet hold #164's and #166's approvals (PRs #165 and #167 are open), so #169's entry follows
  #161's; merging those PRs will need the three entries kept in order.
- Balance at 04:19 UTC: **USD 4.24**.
- Pilot: `--client deepseek --confirm --limit 20`, 04:33:04 to 04:44:03 UTC (a Saturday, off-peak).
  112 sends, **USD 0.0258**, all `off_peak`, no API error; fingerprint `bc19ba97cbe016479903222bb1578db6`
  on all 112 (RF-57 run 1's). Projected for 272: about **USD 0.35**. Cache-miss tokens a send: 404
  (RF-57 run 1: 353). Every person in view had the full line (105 of 105).
- Unreadable after retries: 5 of 106 decision points (RF-57 run 1: 45 of 1,363, 0.033), all format
  slips seen before (a `start` of `"other_passes"`, an `until` at 0 m), none about the description.
- Outcomes against RF-57 run 1's same 20 sessions (too few to read): resolved 17 against 20. The 3
  are all aligned starts. Read by hand: `S_head_on_de176842_1caa9a84_r2` is the known left/right
  failure (agent 0 to its left, agent 1 to its right, the same wall; agent 1 is told "moved over to
  your right", says the gap has closed, and keeps going right); `S_head_on_de176842_9950986f_r4` is
  a swap with an assertive walker hurrying at 2.0 m/s.
- Decision [mine, within the approved plan]: nothing to fix; the remaining 252 started at 04:45 UTC.

## Open questions / risks
- **The 10 m detail range is a design choice, not a sourced recognition range.** Whether people can
  judge someone's speed, width and changes of course at 5 to 10 m is not measured here. It is the
  same kind of choice as `resolve_v3`/`v4` (factor lines, age and gender from 10 m).
- **More words, more to misread.** The full line adds the other's speed and every change (slowed
  down, turned). RF-53 found the model mixes up left and right; more lines could help or confuse.
- **Base run.** RF-61 pairs with RF-57 run 1, not RF-55. If the user prefers RF-55 as the base, only
  `templates.factors` changes back to `resolve_factors_v2`.
- **Model fingerprint:** check it against RF-57 run 1's before comparing (memory: drift seen before).

## Summary (fill in at the end)
