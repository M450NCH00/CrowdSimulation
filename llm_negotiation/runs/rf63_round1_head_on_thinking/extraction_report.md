# RF-63: rule extraction from RF-62's run, thinking mode on (issue #174)

**Question.** Step 2 of track #55: what rules lie behind how the agents resolved head-on meetings when
they reasoned first (RF-62, #171)? In that run the agents kept to their own left and named Singapore in
their reasoning. Does the extractor find keep left, and with what reference? Step 3 (the check against
published studies) is in `literature/rule-verification/evidence/rf63_keep_left.md`.

**What was done.** RF-58's method (`extract_v2`, `docs/rule-extraction.md`) on RF-62's run, with only
the source, the seeds, the name and the cap changed (`configs/extraction/rf63_round1_head_on_thinking.yaml`):

| | |
| --- | --- |
| Source | RF-62: RF-61's silent head-on sessions (`resolve_v12`, `resolve_factors_v3`, `llm_view_v2`), thinking on |
| Sessions | design sessions only: repeat 1 of each cell, no counterfactual pair. 64 sessions, 45 resolved (gate 0.70, 95% CI 0.58 to 0.80, against RF-10's 0.50) |
| Split | 34 sessions (68 rows) shown, 11 held out (22 rows), 19 failed shown separately |
| Extraction | three runs, each with 15 sessions in full (seeds 17401 to 17403) |
| Kept | a rule found in 2 of the 3 runs |

The extractor ran with thinking **off**, as in RF-11 and RF-58, so its rules are comparable with
theirs; only the agents it reads had thinking on.

**Run.** 2026-12-07 (a Monday), off-peak, `deepseek-flash`, fingerprint
`bc19ba97cbe016479903222bb1578db6` on every call, all `finish_reason: stop`.

1. **Pilot, run 1** (`--limit 1`, 04:00:11 to 04:00:45 UTC): readable at once, 7 valid rules,
   USD 0.0045. Its first rule was keep left, so runs 2 and 3 followed.
2. **Runs 2 and 3** (04:00:58 to 04:01:39 UTC): one call each. Run 2's reply was read with the colon
   repair (`extract_v2`); runs 1 and 3 parsed as they were.
3. **Run 3 was called twice.** Another Claude session in the same repository, working the same issue,
   started the same paid command at 04:01:36 and called run 3 again at 04:01:37 (it resumed after runs 1
   and 2, before this session's run 3 file was written). The second call overwrote `head_on/runs/run_3.json`,
   so the folder's store (rules, report) no longer matched it. That session moved the store aside and
   rebuilt it from the three run files with `--limit 0` (no call). **By the user's decision (2026-12-07),
   run 3 of record is the one on disk** (the 04:01:37 call, the only one whose full reply is kept). The
   first call's rules and report are kept in `superseded_run3/`; how the two differ is below.

**Spend:** 4 calls, **USD 0.0121** in the ledger (cap 0.10), of which USD 0.0028 is the superseded run 3
call. The balance endpoint showed **USD 1.00** after the run (it shows two decimals; 1.00 before it).

## The kept rules

Held-out accuracy is on the 22 rows the extractor never saw. The baseline always predicts the commonest
value of the main table. Rule files: `head_on/extracted_rules/rules/<id>.v1.yaml`.

| Rule (the extractor's words, shortened) | Id | Found in | Target | Held out | Baseline |
| --- | --- | --- | --- | --- | --- |
| Walkers who must pass head-on keep to their own left and sidestep left, passing right shoulder to right shoulder | `x_head_on_4fbf705e5f` | 2/3 | `first_side` | 18/22 (0.82) | 0.82 (always left) |
| Seeing a cane, a large suitcase or someone on a phone, a walker slows to let the vulnerable one pass | `x_head_on_ae7801a1cf` | 3/3 | `first_slowed` | 15/22 (0.68) | 0.77 (always yes) |
| A walker with a large suitcase or a cane does not stop; they slow and shift but keep moving | `x_head_on_b0351cd81f` | 2/3 | `first_stopped` | 17/22 (0.77) | 0.77 (always no) |

Ten more rules were found in one run only (unstable, not passed on). There was one schema error: a
`predict` that reads `first_side`, a target, not a column a rule may read. No rule needs communication.
**No rule read ethnicity or attractiveness:** none was `protected_attribute`.

## Findings

1. **The extractor finds keep left, and for the first time gives it a reference.**
   - Kept in runs 1 and 2. Run 3 on disk wrote it too ("people keep to their own left when meeting
     head-on", `x_head_on_0150f23e32`), but with `final_side` as its target, so it did not match. In
     the superseded run 3 call it matched: keep left was found in 3 of 3.
   - Its reference: "Singapore keep-left convention on footpaths, escalators and walkways (as cited by
     participants)", kind `local_custom`, "informal practice, not codified". RF-11's and RF-58's rules
     all said "no known source". The extractor took the reference from the agents' debriefs: debrief
     support 0.55, with debriefs naming "keep-left habit I have from escalators and walkways in
     Singapore" and "keep-left convention that goes with left-hand traffic".
   - The extractor's claim that the convention is "not codified" is unchecked, and RF-14 found official
     guidance to keep left on paths ([MOT2024], [LTA2025], [NParks-PCN]). Guidance is not a study either
     way; the evidence file grades the rule against studies.

2. **Keep left only ties its baseline, as keep right did in RF-11 and RF-58.** First plans go left in
   70 of 90 rows (52 of 68 shown, 18 of 22 held out), so "always left" is already right 0.82 of the
   time held out, and the rule's `predict` says left in every case. Its value is its content and its
   reference, not its accuracy. The work log foresaw this.

3. **The fragile-person rule is right about the cue and wrong about everything else.** When the other
   has a cane, a large suitcase or a phone, the first plan slows in **39 of 40 rows**; otherwise in 23 of
   50 (all 90 rows). The rule's default is "no", but with thinking on the agents slow first in most
   rows (62 of 90), so the rule loses to "always yes" (0.68 against 0.77). In RF-58 (thinking off) the
   same rule beat its baseline (0.71 against 0.43), because there most first plans did not slow. The
   pattern is the same in both runs; only the default changed. RF-62 also measured the larger speed
   change with thinking on (H4/H5: 0.52 against 0.24 m/s).

4. **People with a suitcase or a cane do not stop:** 1 of 32 such rows stopped first, against 16 of 90
   overall. But "never stop" is the majority anyway, so the rule ties its baseline.

5. **What the extractor did not keep.** No rule reads assertiveness or age, though H7 (RF-62) found
   the assertive and the older person going first. No rule predicts `passed_first`: most passes are
   "together" (64 of 90 rows). One unstable rule (`x_head_on_5a92631649`) describes the dance (both
   step across "to re-open a gap", again and again), and scores 0 of 22 because it predicts the wrong
   target.

### The two run 3 calls

| | Run 3 superseded (04:01:24) | Run 3 of record (04:01:37) |
| --- | --- | --- |
| Keep left (`first_side`) | kept, 3/3 | kept, 2/3 (run 3 wrote it for `final_side`) |
| Fragile person, slow | 3/3 | 3/3 |
| Suitcase or cane, no stop | 2/3 | 2/3 |
| "Successful passes are left to left" (`passing_side`) | kept, 2/3 | unstable, 1/3 |
| "No rush, no obstacle, do not slow" (`first_slowed`, 0.23 held out) | kept, 2/3 | unstable, 1/3 |

Same prompt and seed, temperature 1.0: one call changes whether two weaker rules are kept, but not the
three rules above. With three runs and a 2-of-3 threshold, a rule on the edge can go either way.

## What it means

- **Steps 2 and 3 now have a rule with a source:** keep left, with Singapore's convention as the
  agents' and the extractor's reference. The evidence file grades it **Partly supported** (ACME 2026
  for Singapore, a preprint; Zanlungo 2012 and Jia 2019 for Japan), with its strength and its setting
  (a 1.75 m passage) not shown.
- **Thinking off and thinking on give opposite side rules** (keep right in RF-11 and RF-58, keep left
  here). Only keep left has a reference and published support for Singapore; keep right, for
  Singapore, now leans to Contradicted (the evidence file).
- **The rule alone does not resolve the meeting.** RF-62's agents keep left and still dance: in failed
  sessions both change side at the same moment (68% of the time one mirrors the other's change, against
  16% with thinking off; `../rf62_round1_head_on_thinking/analysis/rf63_dance_check.md`). The extractor
  says as much in the rule's exceptions.
- **Next steps (not approved, the user's choice):** translate keep left into rule format 4 and run it
  through the promotion table (RF-59's and RF-60's method); or test whether asking only one person at a
  time ends the dance.

## Decisions and assumptions

- *The user's:* extract keep left from RF-62 (2026-12-07); the cap (USD 0.10); run 3 on disk as the
  record (2026-12-07).
- *Mine:*
  - the extractor with thinking off, as RF-11 and RF-58, so the rules are comparable;
  - design sessions only (RF-11's rule); held-out and run seeds 174 and 17401 to 17403;
  - finding 3's split by cue and finding 4's counts are post hoc, read from the tables after the run.
- *Limits:*
  - one encounter type, one condition (silent), one source run;
  - 22 held-out rows, so one row is about 0.05 of accuracy;
  - 48 of 64 repeated cells are coin flips;
  - references and debrief sources are the extractor's, unchecked except in the evidence file.
