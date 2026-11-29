# RF-40, RF-54, RF-55 and RF-53's thinking pilot against the human targets (issue #159, RF-56)

Targets: `configs/human_targets/head_on_v1.yaml` (sha256 `7b732845fd93`). Method: `docs/human-targets.md`. No model call, USD 0.

**Tolerances** (the user's decision of 2026-10-30, fixed before any rule was measured): a value target is met
within one reported SD of the study's mean; a target with no reported spread is judged on its direction, by the
exact two-sided sign test at 0.05; two studies that disagree are shown with no verdict.

**Every comparison marked `[setting differs]` is in a setting unlike the study's** (each target's `differs` in the
targets file says how). The verdicts are about the simulation against the study's numbers, not proof about people.

## Subjects

| Subject | Head-on pairs | Pairs at three speeds | Crowd runs | Note |
| --- | --- | --- | --- | --- |
| rf40_v9 | 163 | 0 | 0 | RF-40, `resolve_v9`: 163 of 256 silent design sessions resolved by the plans alone |
| rf54_v11 | 191 | 0 | 0 | RF-54, `resolve_v11`: 191 of 256 silent design sessions resolved by the plans alone |
| rf55_v12 | 206 | 0 | 0 | RF-55, `resolve_v12`: 206 of 256 silent design sessions resolved by the plans alone |
| rf53_v9_thinking | 46 | 0 | 0 | RF-53 pilot, `resolve_v9`, thinking on (repeat 1): 46 of 64 silent design sessions resolved by the plans alone |

## Verdicts

| Target | rf40_v9 | rf54_v11 | rf55_v12 | rf53_v9_thinking |
| --- | --- | --- | --- | --- |
| H1 [setting differs] | within: 0.9214 (n 85) | within: 0.8673 (n 95) | within: 0.9334 (n 102) | within: 0.8212 (n 19) |
| H2 [setting differs] | within: 0.8985 (n 78) | within: 0.9128 (n 96) | within: 0.8938 (n 104) | within: 0.8195 (n 27) |
| H3 [setting differs] | not comparable | not comparable | not comparable | not comparable |
| H4 [setting differs] | 0.2868 m/s; 0.9233 slow | 0.2381 m/s; 0.8953 slow | 0.2608 m/s; 0.9248 slow | 0.5773 m/s; 0.913 slow |
| H5 | 0.2868 m/s; 0.9233 slow | 0.2381 m/s; 0.8953 slow | 0.2608 m/s; 0.9248 slow | 0.5773 m/s; 0.913 slow |
| H6 [setting differs] | agrees: 58 to 17, p 2e-06 | agrees: 61 to 17, p 1e-06 | agrees: 70 to 14, p 0 | agrees: 17 to 4, p 0.0072 |
| H7 [setting differs] | opposite (assertiveness, older) | opposite (assertiveness, older) | opposite (assertiveness) | opposite (assertiveness, older) |
| H8 [setting differs] | agrees: 56 to 21, p 8.2e-05 | agrees: 80 to 16, p 0 | agrees: 70 to 32, p 0.000213 | agrees: 20 to 7, p 0.0192 |
| C1 [setting differs] | not comparable | not comparable | not comparable | not comparable |
| C3 [setting differs] | not comparable | not comparable | not comparable | not comparable |

How to read a cell: a value target gives the subject's mean and the pairs it applies to; a direction target
gives how many seeds, pairs or runs went the study's way against the other (H3 also its mean start of turning
at 1.15, 1.42 and 1.78 m/s; C1 how many runs separated, and the mean share on their own right); H4 and H5 give
the mean speed change and the share of walkers slowing by more than 0.1 m/s, with no verdict.
**A significant direction can be a small effect**: these runs are nearly deterministic, so a consistent
difference of centimetres is significant. Read H3 with its numbers.

**Pass distance over all pairs, any ages** (no round 1 rule reads age, so in the rule arms and plain ORCA the
distance does not depend on who the two are; the realistic crowd gives few pairs of two young adults):

| Subject | Pairs | Mean centre distance (m) | Smallest | Largest |
| --- | --- | --- | --- | --- |
| rf40_v9 | 163 | 0.9104 | 0.625115 | 1.252418 |
| rf54_v11 | 191 | 0.8902 | 0.600291 | 1.229824 |
| rf55_v12 | 206 | 0.9134 | 0.610358 | 1.253425 |
| rf53_v9_thinking | 46 | 0.8202 | 0.616404 | 1.010332 |

## Paired: the same sessions, resolved in both runs

A run that resolves more is judged above on more sessions, perhaps the harder ones. Here each measure is
compared session by session, in the sessions both runs' plans resolved (same people, seeds and order of
asking): the two means, the median of the later run minus the earlier, how many sessions went up and down,
and the exact two-sided sign test (ties dropped). Not a human target; it says what changed.

**RF-55, `resolve_v12` against RF-40, `resolve_v9`**: 135 sessions resolved in both.

| Measure | n | Earlier | Later | Median later minus earlier | Up / down | p |
| --- | --- | --- | --- | --- | --- | --- |
| Pass distance, centre to centre (m) | 135 | 0.9062 | 0.9053 | 0.0074 | 72 / 63 | 0.491 |
| Lateral deviation, both together (m) | 135 | 1.0102 | 0.9979 | -0.025 | 56 / 77 | 0.0825 |
| Share of the deviation taken by the one who deviated more | 135 | 0.6039 | 0.6131 | 0.003 | 73 / 61 | 0.342 |
| Start of turning before the closest point, mean of the two (m) | 135 | 4.0902 | 4.2405 | 0.0508 | 76 / 59 | 0.168 |
| Speed change, mean of the two (m/s) | 135 | 0.2878 | 0.2533 | -0.0126 | 57 / 78 | 0.0848 |

**RF-54, `resolve_v11` against RF-40, `resolve_v9`**: 123 sessions resolved in both.

| Measure | n | Earlier | Later | Median later minus earlier | Up / down | p |
| --- | --- | --- | --- | --- | --- | --- |
| Pass distance, centre to centre (m) | 123 | 0.9047 | 0.891 | -0.0217 | 55 / 68 | 0.279 |
| Lateral deviation, both together (m) | 123 | 1.0193 | 0.9505 | -0.05 | 42 / 80 | 0.000741 |
| Share of the deviation taken by the one who deviated more | 123 | 0.6007 | 0.6193 | -0.0 | 59 / 63 | 0.786 |
| Start of turning before the closest point, mean of the two (m) | 123 | 4.1009 | 4.0419 | -0.0344 | 58 / 65 | 0.589 |
| Speed change, mean of the two (m/s) | 123 | 0.293 | 0.2322 | -0.0473 | 39 / 84 | 6.1e-05 |

**RF-55, `resolve_v12` against RF-54, `resolve_v11`**: 157 sessions resolved in both.

| Measure | n | Earlier | Later | Median later minus earlier | Up / down | p |
| --- | --- | --- | --- | --- | --- | --- |
| Pass distance, centre to centre (m) | 157 | 0.8912 | 0.9144 | 0.0215 | 85 / 72 | 0.338 |
| Lateral deviation, both together (m) | 157 | 0.9646 | 1.0026 | 0.0499 | 91 / 64 | 0.0364 |
| Share of the deviation taken by the one who deviated more | 157 | 0.6156 | 0.6111 | 0.0 | 80 / 75 | 0.748 |
| Start of turning before the closest point, mean of the two (m) | 157 | 4.1079 | 4.2185 | 0.0215 | 87 / 70 | 0.201 |
| Speed change, mean of the two (m/s) | 157 | 0.238 | 0.262 | 0.0122 | 87 / 70 | 0.201 |

**RF-53 pilot, `resolve_v9`, thinking on (repeat 1) against RF-40, `resolve_v9`**: 28 sessions resolved in both.

| Measure | n | Earlier | Later | Median later minus earlier | Up / down | p |
| --- | --- | --- | --- | --- | --- | --- |
| Pass distance, centre to centre (m) | 28 | 0.8834 | 0.8286 | -0.053 | 11 / 17 | 0.345 |
| Lateral deviation, both together (m) | 28 | 0.9819 | 0.8077 | -0.175 | 4 / 24 | 0.00018 |
| Share of the deviation taken by the one who deviated more | 28 | 0.5947 | 0.602 | 0.0023 | 14 / 14 | 1 |
| Start of turning before the closest point, mean of the two (m) | 28 | 3.7034 | 4.1531 | 0.128 | 20 / 8 | 0.0357 |
| Speed change, mean of the two (m/s) | 28 | 0.2495 | 0.584 | 0.4324 | 25 / 3 | 2.7e-05 |

## The targets

**H1.** Two young adults on a collision course pass with their centres this far apart at the closest point. *Rapos V, Cinelli ME, Grunberg R, Bourgaize S, Cretual A, Olivier A-H (2021)*, Results (abstract) (abstract).
Setting: Laboratory, Canada, a 12.6 m pathway, 17 young and 17 older adults, comfortable speed.
Target: 0.93 ± 0.17 m (met from 0.76 to 1.1).
- Differs: crossing paths at several angles in the study; head-on in the simulation
- Differs: [inferred] the distance is between body centres (Meerhoff2018's method in the same line of work); Rapos2021's own methods were not read

**H2.** When an older adult is on a collision course, the two pass closer than two young adults do. *Rapos V, Cinelli ME, Grunberg R, Bourgaize S, Cretual A, Olivier A-H (2021)*, Results (abstract) (abstract).
Setting: As H1.
Target: 0.79 ± 0.18 m (met from 0.61 to 0.97).
- Differs: the abstract does not say whether the other walker was older or young
- Differs: crossing paths at several angles in the study; head-on in the simulation
- Differs: [inferred] the distance is between body centres, as H1

**H3.** A walker starts to turn further before the point of minimal distance the faster it walks. *Huber M, Su Y-H, Krueger M, Faschian K, Glasauer S, Hermsdoerfer J (2014)*, Table 1 (start of turning, 180 degrees); Results 2.2; Methods 4.4 (definitions) (full text).
Setting: Laboratory, Germany, instructed speeds; the other walker (the interferer) went straight and did not avoid.
Reported: {"fast": 2.7, "normal": 2.4, "slow": 2.1, "speeds_mps": {"fast": 1.78, "normal": 1.42, "slow": 1.15}}.
- Differs: in the study only one walker avoided; in the simulation both may, unless the scenario makes one go straight
- Differs: the authors note that some starts coincided with the first tracked point, so the true values may be larger

**H4.** In a head-on meeting walkers change their path and not their speed. *Huber M, Su Y-H, Krueger M, Faschian K, Glasauer S, Hermsdoerfer J (2014)*, Results 2.1 and 3.1; Table 1 (no start of braking at 180 degrees) (full text).
Setting: As H3.
- Differs: in the study only one walker avoided

**H5.** In a head-on meeting walkers slow down significantly while they decide on which side to pass. *Moussaid M, Helbing D, Garnier S, Johansson A, Combe M, Theraulaz G (2009)*, Section 4.2 and Figure 3 (the decision zone) (full text).
Setting: Laboratory, France, a corridor 7.88 x 1.75 m, 40 people aged 18 to 30.

**H6.** The walker who gives way (passes second) contributes more to the avoidance than the one who passes first. *Olivier A-H, Marin A, Cretual A, Berthoz A, Pettre J (2013)*, Abstract (abstract).
Setting: Laboratory, France, crossing paths.
- Differs: crossing paths at several angles in the study; head-on in the simulation, where both may pass "together"

**H7.** Who passes first is predicted by the walkers' initial speed and heading, not by gender, height or personality traits. *Knorr AG, Willacker L, Hermsdoerfer J, Glasauer S, Krueger M (2016)*, Abstract (experiments 1 and 2) (abstract).
Setting: Laboratory, Germany, pairs at their natural speed on paths that would collide halfway.
- Differs: which personality traits were measured is not in the abstract; the simulation tests the traits its people have (assertiveness, and age and gender)

**H8.** When an older adult meets a young adult, the young adult contributes more to the avoidance, whoever passes first. *Rapos V, Cinelli ME, Grunberg R, Bourgaize S, Cretual A, Olivier A-H (2021)*, Results (abstract) (abstract).
Setting: As H1.
- Differs: crossing paths at several angles in the study; head-on in the simulation

**C1.** In a two-way street flow the two directions separate, each keeping mostly to one side of the street. *Moussaid M, Helbing D, Garnier S, Johansson A, Combe M, Theraulaz G (2009)*, Section 4.4 (ii) and Figure 5b (observed, blue bars) (full text).
Setting: Field, Bordeaux (Sainte-Catherine street), 2,670 pedestrians tracked in an 8 x 6 m field, inflow about 0.65 per second each way.
Reported: {"own_right": 0.77, "own_left": 0.23}.
- Differs: the simulation's flow starts all at once on a lattice; the street's people entered over 30 minutes
- Differs: which side is kept is a parameter by place (sides, below); this target judges the separation, not the side

**C3.** In a two-way flow walking speed falls as density rises, and the flow per metre of width levels off from about 1.0 person per square metre. *Zhang J, Klingsch W, Schadschneider A, Seyfried A (2012)*, Sections 2, 4.1 and 4.3; Conclusion (full text).
Setting: Laboratory, Duesseldorf, up to 350 participants, mostly students, corridors 3.0 and 3.6 m wide.
Reported: {"free_speed_mps": 1.55, "free_speed_sd_mps": 0.18, "plateau_from_density_per_m2": 1.0, "peak_specific_flow_per_m_s": 1.5, "at_density_per_m2": 2.0}.
- Differs: the simulation's corridor is 4.0 m wide
- Differs: the free speed spread (1.55 +/- 0.18 m/s) is of the free walk, not of the speed at a density, so it is shown and not used as a tolerance

## Sides (a parameter by place, not judged)

For Singapore no published study was found (#69), so no side is judged. Places with a study:

- france: right {"both_walk": {"right": 0.8, "left": 0.2}, "other_stands": {"right": 0.6, "left": 0.41}, "street_flow": {"right": 0.77, "left": 0.23}} (moussaid2009, full text, figures read by pixel measurement)
- beijing: right {"right": 0.6875} (circle_antipode2019, full text, preprint)
- korea: left {"kept_left_under_a_keep_left_rule": 0.593, "said_they_prefer_right": 0.737} (jung2013, abstract)
- japan: left {} (echeverria2026, full text)

| Subject | Both on own left | Both on own right | Mixed | Share left |
| --- | --- | --- | --- | --- |
| rf40_v9 | 29 | 134 | 0 | 0.1779 |
| rf54_v11 | 57 | 134 | 0 | 0.2984 |
| rf55_v12 | 62 | 144 | 0 | 0.301 |
| rf53_v9_thinking | 38 | 8 | 0 | 0.8261 |

**The side both ways.** The corridor is symmetric about its centre line, so a rule that turns right in place of
left gives the mirror image of the left-turn rule's runs: every target but the side is the same, apart from the
baseline's random perturbation `[derived: mirror symmetry; not run]`. Which side matches Singapore is unknown.

## Left out

- **C2** (moussaid2009): At low density a two-way flow spreads almost uniformly across the street. Reason: a result of the authors' model (their Supplementary Figure 6), not an observation; under decision 6 it is not human evidence.
- **H9** (none): Walkers do not stop or back up in a head-on meeting. Reason: no study read reports stopping or backing up, and none counts them; the simulation's stops and backing up are reported, not judged.
