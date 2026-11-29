# Work Log — Issue #161: RF-57, H7: does the persona or the situation decide who passes first? Run 1: trait words

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/161
**Branch:** feat/161-rf57-h7-assertiveness-wording (cut from `feat/159-rf56-human-targets-recent`, which is
stacked on `feat/157-rf55-short-moved`; neither PR, #160 and #158, is merged yet)
**Started:** 2026-11-29 04:01 UTC

## Understanding the issue
RF-56 (#159) found H7 fails in every recent run: the persona who "tends to hold their ground" passes first
(RF-55: 37 of 42), against Knorr2016 (personality does not predict who passes first; speed and heading
do). The user said (2026-11-29) "I would rather we do H7 now". Looking into it:

- `resolve_factors_v2`'s lines are "You are determined and tend to hold your ground" and "You are
  easy-going and tend to give way": the line names the very behaviour H7 checks.
- Round 1's two people both walk at 1.3 m/s (`configs/scenarios/wide_corridor_head_on.yaml`), heading
  straight at each other, so nothing situational can decide, and H7's other half is untested.
- Knorr2016's full text (which traits it measured, RF-14's `[needs full text]`) is only on mediaTUM,
  behind an Anubis bot check (also figshare: metadata only; UTAS: a challenge page). Stubbed as
  "browser": http://mediatum.ub.tum.de/node?id=1358674.

The user's decisions (2026-11-29, from my options): **both experiments, wording first** (run 2, a speed
difference, waits for run 1's result), and **"trait words only"**: "You are confident and assertive." /
"You are mild-mannered and agreeable." (my phrasings, chosen by the user).

## Plan
1. `resolve_factors_v3` (v2 except the two lines), frozen in MANIFEST.
2. `configs/resolution/rf57_round1_head_on_trait_words.yaml`: RF-55's config with only the name, the
   factor template and a placeholder cap changed.
3. Tests; mock rehearsal; cost estimate; ask the user for approval and a cap.
4. Once approved: balance, fingerprint, pilot, run off-peak, analysis (H7 by RF-56's method, paired with
   RF-55; resolved share; the other targets), report.

## Progress log

### 2026-11-29 04:01 UTC — start
- Issue #161 created, branch cut, the free check of Knorr2016 tried and blocked (above).

### 2026-11-29 04:20 UTC — template, config, tests
- `resolve_factors_v3.yaml` (sha256 `16d5c55d…`), MANIFEST entry (additions only). Diff against v2: the
  header, the version, a version-3 note in the description, and the two lines.
- Config: diff against RF-55's body is the name, the description, a condition comment, `templates.factors`
  and `budget.cap_usd: 0.01` (placeholder). `--plan`: 272 silent sessions.
- `tests/test_rf57_trait_words.py`: 8 passed. `test_ethnicity.py`'s list of configs written after #92
  gains RF-57's (the known enumeration).
- Decision of mine (to check): the version-3 note is appended to the description, so v3's description
  starts with v2's word for word (tested).
- Next step: the mock rehearsal (running).

### 2026-11-29 04:35 UTC — mock rehearsal, the analysis, the cost estimate
- Mock rehearsal: `python run_experiment.py configs/resolution/rf57_round1_head_on_trait_words.yaml --out
  runs_mock/rf57`, 04:04 to 04:28 UTC. 272 sessions completed, USD 0. 2,717 calls (RF-55's mock: 2,717),
  1,358 prompt tokens a call (RF-55's mock: 1,360). In the session records "confident and assertive"
  1,880 times and "mild-mannered and agreeable" 6,183 times; "hold your ground" and "tend to give way" never.
- Analysis built before the run: `negsim/human_targets/assertiveness.py` (`python -m
  negsim.human_targets.assertiveness`): RF-56's targets for both runs; paired by session, whether the
  assertive person passed first (one assertive person, resolved in both), McNemar exact; resolved, paired.
  Two unit tests added (10 in `test_rf57_trait_words.py`, all pass).
- **Cost estimate** (off-peak): RF-55's real run cost USD 0.3420 for 2,116 calls; the mock's call count is
  the same as RF-55's mock. **About USD 0.34** at RF-55's real count, up to 0.44 at the mock's.
- Next step: ask the user for approval and a cap; record them in `CLAUDE.md` before any paid call.

## Open questions / risks
- If the effect stays with trait words, it is the model's own link from assertiveness to going first, and
  Knorr2016 contradicts it (if it measured a comparable trait). If it vanishes, round 1's persona line was
  an instruction, and RF-11's and RF-14's assertiveness findings need that caveat.
- "Assertive" is a stronger word than "determined"; the result is about these words, not every wording.
- Run 2's design (which person is faster, by how much, which wording) waits for run 1.

## Summary (fill in at the end)
