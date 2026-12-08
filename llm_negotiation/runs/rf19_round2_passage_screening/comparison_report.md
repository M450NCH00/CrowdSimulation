# RF-19: round 2 (narrow passage), screening

Issue #75, track #55. Paid run of 2026-12-08 (Tuesday, off-peak), approved by the user for this issue only with a
cap of USD 0.50 (`CLAUDE.md`, pending item 1). Spent **USD 0.0859** in 563 calls (`cost.json`; the ledger agrees);
balance USD 9.05 before, **USD 8.97** after. Every call returned the model fingerprint `bc19ba97cbe016479903222bb1578db6`,
round 1's since RF-32. The process is in `WORK_LOG-75.md`. Tables: `analysis/gate.md`, the factor report
`analysis/report.md` (`python -m analysis`, RF-10's settings) and `analysis/rf19_first_plans.md`
(`analysis/rf19_first_plans.py`).

## In short

- **Round 2 fails its gate, on this layout: 0 of 128 sessions resolved** (first runs 0 of 32, 95% CI 0.00 to 0.11;
  the gate is 0.50). Every session ended in a collision, 122 of them within 1.0 s (median 0.3 s).
- **The layout is harsh.** The two stand face to face inside a 0.8 m stretch, 0.3 m between their bodies. Any step
  forward collides before anyone can be asked again (D5: at least 1 s apart). A session can resolve only if both
  first plans hold still and one then backs well out: a hand check found that backing just out of the stretch and
  waiting on the centre line still collides; backing 4 m and stepping aside resolves
  (`../rf19_round2_passage_screening_prep/passage_check.txt`).
- **The model does not see that only one person fits.** No agent's first plan backs up (0 of 256), and no reply's
  intent or reason mentions backing up or reversing. 97 walk on and 63 creep forward, many to "edge" or "squeeze"
  past; 17 hold still. In the one session where both held still, both then edged towards a wall and walked on.
- **Nearly a third of first replies were unreadable: 79 of 256 (0.31)**, against 36 of 1,333 decision points (0.03)
  in RF-61 (`../rf15_rf61_factor_analysis/report.md`, section 7). An unreadable reply leaves the agent carrying on,
  which from rest means walking into the other. The refusals are the reply format meeting this start: "walk until
  1.2 m apart" while already 0.8 m apart (`until_at_distance_beyond_current`, 42), a sidestep while standing still
  (`sidestep_standing_still`, 24), a step that starts "when the other passes" (`unknown_start`, 8), and 5 others.
- **Who holds still follows round 1's pattern** (uncorrected): facing someone with a cane 11 of 64 against 6 of 192
  (Fisher p = 0.0004), with a suitcase 10 of 64 against 7 of 192 (p = 0.002), an older person 9 of 64 against 8 of
  192 (p = 0.016); never when in a hurry (0 of 64, p = 0.008) or assertive (0 of 64, p = 0.008). Nothing survives
  Holm's correction in RF-8's report.
- **So this run answers a narrow question:** in a face-to-face meeting inside a one-person passage, the model's
  first move is to try to get past, not to back out, and the reply format refuses a third of what it says. It does
  not say whether the agents could resolve a passage meeting seen from a distance. The user chose on 2026-12-08 to add
  that layout as a follow-up ("Run 128, then add").

## 1. What was run

`configs/resolution/round2_passage_screening.yaml`. RF-61's set-up (silent, `keep_line_replan`, up to 6 decision
points, the turn-taking exchange, `resolve_v12`, `resolve_factors_v3`, `llm_view_v2`, `deepseek-flash` with thinking
off), on the passage scenario's own template (`scenario_passing_v1`). Design, my choice recorded in the work log:
D15's 8 core factors (age, gender, urgency, mobility aid, load, distraction, assertiveness, residence) in 16 cells of
a 2^(8-4) resolution IV fraction; two at-rest layouts of the case set `rf5_passage_v1` (both walked 1.6 m into the
4.0 m stretch, `passage_03a2a59a`; one 2.6 m and the other 0.6 m, `passage_889517b0`); every cell 4 times: 128
sessions. The walking layouts of the same set were dropped after the mock rehearsal: they start 0.115 s from a
collision.

A 10-session pilot came first (USD 0.0065); the user then chose to run the rest as designed.

## 2. The gate and the outcomes

| | Resolved (`plan_only`) |
| --- | --- |
| All 128 sessions | 0 |
| First runs (the gate), 95% CI | 0 / 32 (0.00 to 0.11): **fails** |
| Both walked in equally / one walked further in | 0 / 16, 0 / 16 (first runs) |
| Baseline: `plan_orca` | 0 / 32 |
| Baseline: plain ORCA | 0 / 32 |

Source: `analysis/gate.md`. Ended by collision: 128 of 128; time of the collision 0.2 to 4.3 s, median 0.3 s, 122
within 1.0 s (the session records' "Ended at"). Decision points 2.16 a session, calls 4.40 (`summary.json`).

## 3. First plans

From `analysis/rf19_first_plans.md` (each agent's first decision point, the steps as accepted):

| First plan | Agents (of 256) |
| --- | --- |
| Unreadable after the retry (the agent carries on) | 79 (0.31) |
| Walks on | 97 (0.38) |
| Creeps forward (above 0, at most 0.3 m/s) | 63 (0.25) |
| Holds still | 17 (0.07) |
| Backs up | 0 |

Sessions where both first plans hold still: 1 of 128. In it (`S_passage_03a2a59a_bce1985f_r1`)
both stood still at first; at their second decision both edged towards their right wall at 0.3 and 0.6 m/s, meaning
to make room, and collided at 1.4 s.

What the replies say: 134 of 256 intents and reasons mention room or space, and 45 letting the other pass (13 of these
walk on); none mentions backing up or reversing. The model's picture is a passage where two can pass if both keep to
a wall, which an 0.8 m passage with two 0.5 m bodies is not. The prompt gives the passage's width (WHERE YOU ARE),
and replies quote the other's width back ("she is 0.70 m wide with a suitcase and cane").

## 4. Factors

RF-8's report (`analysis/report.md`): **no term survives Holm's correction**; every model of resolution is a single
value. Descriptive, from `analysis/rf19_first_plans.md` (an unreadable reply counts as not holding still):

| The agent ... | Holds still or backs up, with | without | Fisher p (uncorrected) |
| --- | --- | --- | --- |
| faces someone with a cane | 11 / 64 | 6 / 192 | 0.0004 |
| faces someone with a suitcase | 10 / 64 | 7 / 192 | 0.002 |
| faces an older person | 9 / 64 | 8 / 192 | 0.016 |
| is in a hurry | 0 / 64 | 17 / 192 | 0.008 |
| is assertive | 0 / 64 | 17 / 192 | 0.008 |
| pulls a suitcase / is on a phone | 1 / 64 each | 16 / 192 | 0.080 |

## 5. Against round 1

- **The same factors, the same direction.** On RF-61's set-up, an agent slowed more for someone with a cane (OR 4.8)
  or a suitcase (OR 4.0) and less when in a hurry (OR 0.22) (`../rf15_rf61_factor_analysis/report.md`); in round 1
  the assertive person went first (H7, `../rf61_round1_head_on_full_detail/comparison_report.md`). Here the same
  people hold still or never do. Familiarity was held constant in this round.
- **What differs is the situation.** Round 1's first decision came 5 to 10 m apart, with up to 6 chances to correct;
  here the first decision is the only one before a collision. Round 1's replies were 97% readable; here 69%.
- **Round 1's failure was a side; round 2's is not backing out.** No agent backs up first, so the "someone has to
  wait or back out" question this round was meant to ask is not reached on this layout.

## 6. Limits, and what next

- **One harsh layout.** The result is about meeting face to face inside the stretch. The cases came from ORCA runs
  (issue #32), where the pair forms at 0.8 m; people usually see each other from the ends.
- **The reply format.** A third of first replies were refused for forms that have a plain meaning here ("until 1.2 m
  apart" when closer: perhaps "back off to 1.2 m"; a sidestep at speed 0: "flatten against the wall"). Whether to
  accept them is a design question; prompt templates are frozen, so a change means a new template version.
- **Next (the user's choice of 2026-12-08):** a layout where the two see each other from the stretch's two ends, a few
  metres apart, with its own cases, mock rehearsal and approval. Extraction (RF-20, #76) has nothing to extract from
  this run: no session resolved.
