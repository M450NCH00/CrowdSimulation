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

### 2026-11-29 04:04 UTC — template, config, tests
- `resolve_factors_v3.yaml` (sha256 `16d5c55d…`), MANIFEST entry (additions only). Diff against v2: the
  header, the version, a version-3 note in the description, and the two lines.
- Config: diff against RF-55's body is the name, the description, a condition comment, `templates.factors`
  and `budget.cap_usd: 0.01` (placeholder). `--plan`: 272 silent sessions.
- `tests/test_rf57_trait_words.py`: 8 passed. `test_ethnicity.py`'s list of configs written after #92
  gains RF-57's (the known enumeration).
- Decision of mine (to check): the version-3 note is appended to the description, so v3's description
  starts with v2's word for word (tested).
- Next step: the mock rehearsal (running).

### 2026-11-29 04:28 UTC — mock rehearsal, the analysis, the cost estimate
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

### 2026-11-29 04:40 UTC — approval, cap, balance and the pilot (24 sessions, paid, off-peak)
- The user chose "Approve, cap USD 0.60 (Recommended)": all 272 sessions, run 1 only. Recorded in
  `CLAUDE.md` (pending sign-offs, item 1) and the config, with a test that the two agree (commit
  `9dc84c896`; my first edit of the test broke a string with a heredoc's `\n`, fixed before committing).
- Balance (`GET /user/balance`, the key not printed): **USD 4.91** at 04:29 UTC, as recorded after RF-55.
- Pilot: `--client deepseek --confirm --limit 24`, 04:30:14 to 04:39:23 UTC (a Sunday, off-peak). 179
  calls, **USD 0.0307** (RF-55's pilot: 0.0281), all `off_peak`, no error. Projected for 272: about USD 0.35.
- Checks: fingerprint `bc19ba97cbe016479903222bb1578db6` on all 179 (RF-40's, RF-54's and RF-55's); the
  opening prompt of all 48 people is RF-55's word for word once the assertiveness line is swapped (11
  assertive, 37 agreeable). One session read by hand (`S_head_on_de176842_c36d5d49_r4`): the assertive
  person, hurrying to an emergency room, sidesteps right and keeps speed; the other gives room. Reasons
  name the errand and the other person, not the trait.
- Outcomes against RF-55's same 24 (too few to read): resolved 22 against 16.
- Decision [mine, within the approved plan]: nothing to fix; the remaining 248 started at 04:41 UTC.

### 2026-11-29 06:18 UTC — the run (248 sessions, paid, off-peak) and the analysis
- `--client deepseek --confirm`, 04:41 to 06:18:18 UTC. All 272 completed. Ledger for the experiment: 1,968
  calls (1,424 decisions, 544 debriefs), **USD 0.3208** (cap 0.60), all `off_peak`, no errors; fingerprint
  `bc19ba97…` on all 1,968. Balance at 06:19 UTC: **USD 4.59** (4.91 less 0.32). `CLAUDE.md`'s Budget updated.
- Analysis (`python -m negsim.human_targets.assertiveness`). Its first run failed: `markdown()` indexed the
  subjects dict as a list. Fixed. It now writes `analysis/rf57_assertiveness.{json,md}`.
- Decision [mine, after the run, post hoc]: the paired McNemar test had only 10 sessions with one person
  first in both runs (most resolved passes are "together"). So I added an unpaired Fisher test and the
  one-first/together split to the analysis, and labelled both as post hoc.
- Results (`comparison_report.md`): the assertive person goes first in 28 of 42 against 37 of 42 (p 0.044
  within the run, above H7's 0.0167); H7 is still "opposite", now on gender (48 to 26, p 0.014), which is
  borderline; resolved 228 against 206 of 256 (p 0.008); the other targets unchanged. Keyword counts:
  v2's line was quoted back in decisions, v3's rarely.
- README RF-57 row added.

## Open questions / risks
- If the effect stays with trait words, it is the model's own link from assertiveness to going first, and
  Knorr2016 contradicts it (if it measured a comparable trait). If it vanishes, round 1's persona line was
  an instruction, and RF-11's and RF-14's assertiveness findings need that caveat.
- "Assertive" is a stronger word than "determined"; the result is about these words, not every wording.
- Run 2's design (which person is faster, by how much, which wording) waits for run 1.

## Summary (fill in at the end)
- **Run 1 done** (USD 0.3208 of 0.60; balance USD 4.59). With trait words, the share of assertive people who
  pass first falls from 88% to 67%, and the effect is no longer significant under H7's correction. So
  round 1's assertiveness effect was partly the persona line naming the behaviour, and RF-11's and RF-14's
  assertiveness findings need that caveat. A smaller association remains (p 0.044 uncorrected).
- H7 still fails, now borderline on gender (women first, p 0.014; present but not significant in RF-55).
- v3 resolves more sessions (228 against 206 of 256), with no target lost.
- Open: run 2 (a speed difference, counterbalanced against assertiveness) needs its own design, approval
  and cap; #161 stays open for it. Knorr2016's full text is still to be read (browser download).

# Run 2: a speed difference (branch `feat/161-rf57-run2-speed`, cut from `origin/main` after PRs #158, #160 and #162 merged)

## Understanding (2026-11-29)
- Free checks: per-agent speeds already exist (`agents.overrides`, used by `overtaking.yaml` at 1.48 / 1.10
  m/s); agents are told both speeds in m/s (`resolve_v12`'s `self_motion` and `seen_motion`). The resolution
  layer has no crossing plug-in (passing only: head-on, passage, overtaking).
- **Flaw raised with the user:** in head-on, `who_passed_first` is the first out of the conflict zone, so the
  faster walker leaves first by kinematics alone; H7's speed half would pass mechanically. Knorr2016 used
  crossing paths.
- The design's `mapping` factor is balanced against `assertiveness` (64 sessions each of assertive p1 with
  p1 the lower or the higher agent), so with agent 0 always faster, assertive-and-faster and
  assertive-and-slower come out 64 each with no change to the design.
- The user's decisions (2026-11-29): **head-on with a speed gap** (my recommendation; read the 64 sessions
  where the assertive person is slower, and report the speed half against plain ORCA as a mechanical
  baseline, not as a pass), and **1.48 against 1.10 m/s** (Moussaid 2009's mean +/- SD).

## Plan (run 2)
1. New files only: `configs/cases/rf57_source_head_on_speeds.yaml` (source, plain ORCA, round 1's two
   geometries) and `configs/cases/rf57_speed_cases_v1.yaml` (case set `rf57_speed_v1`).
2. Run the source, extract the cases, check their speeds and the baseline's who-first.
3. `configs/resolution/rf57_round1_head_on_speeds.yaml`: run 1's config with only the geometries (and name,
   cap) changed; tests; mock rehearsal; cost estimate; ask for approval and a cap.

## Progress log (run 2)

### 2026-11-29 07:20 UTC — run 2's cases, config, analysis and mock rehearsal (no paid call)
- Source: `python run_experiment.py configs/cases/rf57_source_head_on_speeds.yaml` (06:51 UTC, plain ORCA, 4
  runs, no model calls). Recorded `dirty: true` only for the untracked `presentations/` folder (the user's;
  no tracked change, `git status --untracked-files=no` empty). Both agents at 1.48 / 1.10 m/s, as configured.
- Cases: `python -m negsim.rulegen.cases extract configs/cases/rf57_speed_cases_v1.yaml`: set `rf57_speed_v1`,
  `head_on_eeca610e` (aligned) and `head_on_b9b68d1f` (20 cm apart), format 2, perception schema 3, T3 (plain
  ORCA passes 0.2 and 0.5 mm apart), formed at 1.4 s, 12.39 m apart. `cases check`: the store matches its
  manifest.
- Config `configs/resolution/rf57_round1_head_on_speeds.yaml`: run 1's, with only the name, the description,
  `design.geometries` and a placeholder cap (0.01) changed. All 272 sessions map one to one onto run 1's
  (same people, cells, repeats); assertive-and-faster 64, assertive-and-slower 64 design sessions.
- Analysis built before the run: `negsim/human_targets/speed_gap.py` (`python -m
  negsim.human_targets.speed_gap`): faster first in plan_only against plain ORCA; the assertive person's
  side (faster or slower) against who passed first, with Fisher's exact test; RF-37's H7 checks unchanged,
  plain and with "the faster walker" as the known factor (#124's method), with the judge's "speed does not
  differ" note replaced; resolved, paired with run 1; RF-56's targets.
- Decision [mine, to check]: the judge (`judge.py`) is not changed; its H7 note is replaced in this report
  only, and speed is tested in this report's own tables.
- Tests: `tests/test_rf57_speeds.py`, 9 passed. `test_ethnicity.py`'s list of configs written after #92
  gains run 2's config (the known enumeration).
- Mock rehearsal (`--out runs_mock/rf57_speeds`, 06:52 to 07:19 UTC): 272 completed, 2,731 calls (run 1's
  mock 2,717), 1,358 prompt tokens a call. Agents are told their own speed ("You are walking at 1.48 m/s")
  and see the other's ("They are walking at 1.48 m/s", 120 times). The analysis runs on it. Plain ORCA:
  the faster walker first in 256 of 256 sessions, so the mechanical baseline is total.
- **Cost estimate** (off-peak): run 1's real cost USD 0.3208 scaled by the mocks' call counts: **about USD
  0.32**, up to 0.45 at the mock's count.
- Next step: ask the user for approval and a cap; record them in `CLAUDE.md` before any paid call.
- Enumeration tests, updated with a note (the known ones): `test_resolution.py` (`len(PAIRS)`, +2 cases),
  `test_avoidance_runs.py` (`versions[5]`, +4 source runs) and `test_rf57_trait_words.py` (run 2's config
  also uses `resolve_factors_v3`). 323 passed in the ten files touched, then the 3 fixed and run 2's 9 pass.

### 2026-11-29 07:44 UTC — approval, cap, balance and the pilot (24 sessions, paid, off-peak)
- The user chose "Approve, cap USD 0.60 (Recommended)" for run 2 only. Recorded in `CLAUDE.md` (pending
  sign-offs, item 1; run 1's entry gets a pointer to it) and the config, with a test that the two agree
  (commit `c3f9e3a23`; a heredoc again turned the test's `\r\n` into real newlines, fixed with Edit
  before committing).
- Balance (`GET /user/balance`, the key not printed): **USD 4.59** at 07:33 UTC, as recorded after run 1.
- Pilot: `--client deepseek --confirm --limit 24`, 07:33:20 to 07:43:20 UTC (a Sunday, off-peak). 184
  calls (136 decisions, 48 debriefs), **USD 0.0320**, all `off_peak`, no error. Projected for 272: about
  USD 0.36. Fingerprint `bc19ba97…` on all 184.
- Opening prompts against run 1's same sessions: they differ only in the speed line ("You are walking at
  1.48 / 1.10 m/s") and, in 12, the wall line. **Caveat [found, not fixed]:** in the aligned case each person
  is 0.875 m from both walls, so the sub-millimetre perturbation decides "0.87" or "0.88". In run 1 the two
  people got opposite roundings; in run 2 both read their right wall as 1 cm farther. That may move which
  side is chosen in the aligned geometry, so side comparisons between runs 1 and 2 carry this caveat; who
  passed first should not depend on it.
- Pilot outcomes (too few to read): resolved 18 of 24; first out: the faster 14, together 4, the slower 0.
  Plain ORCA: the faster first in 24 of 24.
- Decision [mine, within the approved plan]: nothing to fix; the remaining 248 started at 07:44:02 UTC.

### 2026-11-29 09:33 UTC — the run (248 sessions, paid, off-peak) and the analysis
- Run: 07:44:02 to 09:28:34 UTC, 248 sessions, exit 0. With the pilot: 272 completed, 2,047 calls (1,504
  decisions, 543 debriefs), **USD 0.3356** in the ledger (cap 0.60; pilot 0.0320, rest 0.3037), all
  `off_peak`, no error, `deepseek-flash`, fingerprint `bc19ba97…` on all 2,047. Balance after: **USD 4.26**
  (`GET /user/balance`, the key not printed); recorded in `CLAUDE.md`'s Budget.
- Analysis (`python -m negsim.human_targets.speed_gap`): `runs/rf57_round1_head_on_speeds/analysis/`.
  Fix [mine]: p values below the 6-place rounding printed as "0"; they now print "< 1e-6".
- Results: the faster walker passed first in 173 of 177 resolved one-first sessions (plain ORCA 256 of
  256). Assertive and slower: 2 first, 42 the other; assertive and faster: 44 to 0. H7 agrees on the verdict
  of record and with the faster walker held fixed; gender's borderline result from run 1 is gone. H6 moves
  from agrees to not shown (97 to 79, p 0.20). Resolved 223 against run 1's 228 (p 0.60). Passing sides
  barely move (aligned right 84% against 89%), so the wall-rounding caveat matters little.
- Report: `runs/rf57_round1_head_on_speeds/comparison_report.md`; README's RF-57 row updated.

## Summary (run 2)
- **Run 2 done** (USD 0.3356 of 0.60; balance USD 4.26). With a 0.38 m/s speed gap, speed decides who
  passes first (98% the faster), and an assertive person who is slower almost never goes first (2 of 44).
  H7 agrees: no trait predicts who passes first once speeds differ, as Knorr2016 reports for people.
- The agreement is cheap: plain ORCA does the same with no LLM. What run 2 shows is that the agents' plans
  do not override the mechanics, not that they reason about speed (the replies have not been read for it).
- Together with run 1: at equal speeds the persona line decides who passes first (partly as an
  instruction); once speeds differ, speed decides. RF-11's and RF-14's assertiveness findings hold only at
  equal speeds.
- H6's change is read [assumption, untested] as "passes second" no longer marking the one who gave way.
- Open: Knorr2016's full text is still unread (browser download). Tried again just before 09:46 UTC: OpenAlex's only
  open copy is mediaTUM's submitted version, still behind the Anubis bot check (figshare and UTAS give
  metadata only, Europe PMC no full text); waiting for the user to download it.
- Done (the user's request, 2026-11-29): RF-54 to RF-57 added to track #55, with RF-53's stage 2 pilot, the
  balance (USD 4.26), the approvals and the cost per session.
