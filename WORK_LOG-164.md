# Work Log — Issue #164: RF-58, Step 2 on the current set-up: extract the rules from RF-57's two runs

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/164
**Branch:** feat/164-rf58-extract-rf57 (cut from `origin/main` after PR #163 merged)
**Started:** 2026-11-29 09:55 UTC

## Understanding the issue
- Step 2 of track #55: find the rules behind how the agents resolved head-on meetings, on the current
  set-up, with RF-11's method (#66, `docs/rule-extraction.md`).
- The user's choice (2026-11-29, from my recommendation): pool RF-57's two runs. Run 1 is equal speeds;
  run 2 puts one walker at 1.48 m/s and the other at 1.10 m/s. Both use the same people and
  `resolve_factors_v3`. RF-55 is left out because its persona line names the behaviour.
- What RF-11's code cannot do as it is:
  - `extract_v1`'s system text describes the old set-up: the independent condition, deciding once, up
    to three times when talking. The template is frozen, so a new version is needed.
  - The agent table has no speed. The agents are told their own speed and the other's (`resolve_v12`).
    A rule "the faster one goes first" compares two columns, but `predict` compares a column with a
    value only, so a derived column is needed (faster, slower or same).
  - For the silent condition, `signalled` would read "no" where it should be "n/a" (no signal is
    possible).
- Constraint: `extract_v1` and RF-11's configs must keep behaving exactly as before.

## Plan
1. `extract_v2` (new, frozen): RF-11's task and reply format, with the system text for the silent
   condition and deciding again, and three new column meanings: `own_speed_mps`, `other_speed_mps`,
   `speed_vs_other`. The template declares `column_set: 2`; `extract_v1` (no field) stays column set 1.
2. `negsim/extraction`: the column set follows the template (table, prompt, `predict`'s readable
   columns, the stored tables). `signalled` is `n/a` in the silent condition.
3. Config `configs/extraction/rf58_round1_head_on.yaml`, tests (v1 unchanged, v2's columns), a mock
   rehearsal, and a cost estimate.
4. Ask the user for approval and a cap; record them in `CLAUDE.md`; pilot off-peak; run; report.

## Progress log

### 2026-11-29 10:05 UTC — extract_v2, column set 2, config, tests, mock rehearsal (no paid call)
- `extract_v2` (frozen, sha256 `7e524c7c75e2…`): `extract_v1` with only the system text's first
  paragraph and the column meanings changed (a test checks every other key word for word). The
  paragraph now says that each person was told their own walking speed and the speed of anyone they
  could see, that the silent condition allows no signal or speech, and that each person was asked
  again, up to six times. New columns: `own_speed_mps`, `other_speed_mps`, `speed_vs_other`. It
  declares `column_set: 2`.
- `negsim/extraction`: the table's columns and the columns a rule may read follow the template's
  column set (`table.column_set`). `read_predict` and `check_rule` take the readable columns, with
  RF-11's as the default.
  - The speeds are read from the first decision point's view: `me.speed_mps`, and the seen
    partner's `speed_mps`. They count as "same" within 0.05 m/s [my choice: the perturbation moves a
    speed by about 0.01 m/s].
  - `signalled` is `n/a` in the silent condition [my choice: no signal is possible there]. No
    earlier extraction had silent sessions.
- **RF-11 unchanged:** its three prompts render exactly as its paid run recorded them (a test). The
  analysis check `analysis/tests/test_extraction_tables.py` passes. 273 passed, 25 skipped in the
  extraction, translation and template tests.
- Config `configs/extraction/rf58_round1_head_on.yaml`: RF-11's method on RF-57's two runs.
  - Design sessions only: repeat 1 of each cell, no counterfactual pair [RF-11's rule, kept]. That
    gives 128 sessions, 110 resolved (gate 0.86). The main table has 82 sessions (164 rows); 28 are
    held out and 18 failed.
  - Speeds in the main table: same 80 rows, faster 42, slower 42.
  - Held-out seed 164, run seeds 16401 to 16403, `max_tokens` 8000, thinking off.
- Mock rehearsal (`--out runs_mock/rf58`): 3 runs completed, rules stored with fidelity.
- **Cost estimate:**
  - The prompts are 94K to 105K characters, against RF-11's 90K to 96K.
  - RF-11 cost USD 0.0065 to 0.0092 a run. Each of its three runs needed the retry: the first reply
    was not readable YAML.
  - So about **USD 0.02 to 0.04** off-peak for the three runs. The worst-case bound is USD 0.147
    (peak, no cache, full replies, every retry), and the largest single call's bound is USD 0.026.
  - Recommended cap: **USD 0.10**. The guard needs the cap to cover what has been spent plus the
    largest call's bound (0.026), with room for a rerun.
- Next step: ask the user for approval and a cap.

## Open questions / risks
- RF-11's first replies were all unreadable YAML (a colon in an unquoted value), so each run cost two
  calls. `extract_v2` keeps the reply format word for word, so this will likely happen again. It costs
  money, but no data is lost.
- Design sessions only (repeat 1) means the assertive-and-slower cell has 16 sessions in the pool.
  Using all four repeats would put the same cell in both the main and the held-out tables, so the
  held-out score would be inflated.
- 75 of 128 repeated cells are coin flips under RF-8's behaviour key, which includes each person's
  passing side and whether they stopped. Most rows are marked `coin_flip`.

## Summary (fill in at the end)
