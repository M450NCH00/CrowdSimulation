# RF-59's rules against the human targets (issue #168, RF-60)

Targets: `configs/human_targets/head_on_v1.yaml` (sha256 `7b732845fd93`). Method: `docs/human-targets.md`. No model call, USD 0.

**Tolerances** (the user's decision of 2026-10-30, fixed before any rule was measured): a value target is met
within one reported SD of the study's mean; a target with no reported spread is judged on its direction, by the
exact two-sided sign test at 0.05; two studies that disagree are shown with no verdict.

**Every comparison marked `[setting differs]` is in a setting unlike the study's** (each target's `differs` in the
targets file says how). The verdicts are about the simulation against the study's numbers, not proof about people.

## Subjects

| Subject | Head-on pairs | Pairs at three speeds | Crowd runs | Note |
| --- | --- | --- | --- | --- |
| plain | 30 | 90 | 50 |  |
| sidestep_right | 30 | 90 | 50 |  |
| fragile_alone | 30 | 90 | 50 |  |
| both_runnable | 30 | 90 | 50 |  |
| reference_default | 30 | 90 | 50 |  |
| step1_rf57_equal_speeds | 243 | 0 | 0 | 243 of 272 sessions resolved by the plans alone |
| step1_rf57_speed_gap | 235 | 0 | 0 | 235 of 272 sessions resolved by the plans alone |

## Verdicts

| Target | plain | sidestep_right | fragile_alone | both_runnable | reference_default | step1_rf57_equal_speeds | step1_rf57_speed_gap |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1 [setting differs] | outside: 0.5096 (n 1) | within: 0.9084 (n 1) | within: 0.802 (n 1) | within: 0.802 (n 1) | outside: 0.5041 (n 1) | within: 0.9339 (n 132) | within: 0.9166 (n 123) |
| H2 [setting differs] | outside: 0.51 (n 9) | within: 0.9085 (n 9) | within: 0.6392 (n 9) | within: 0.8612 (n 9) | outside: 0.5058 (n 9) | within: 0.9274 (n 111) | within: 0.952 (n 112) |
| H3 [setting differs] | agrees: 30 to 0; m: 2.9801, 3.7168, 4.8504 | opposite: 0 to 30; m: 6.3139, 6.1148, 6.2649 | agrees: 22 to 8; m: 3.847, 4.361, 5.1912 | opposite: 0 to 30; m: 6.2842, 6.1221, 6.2317 | agrees: 30 to 0; m: 3.2347, 4.0412, 5.1245 | not comparable | not comparable |
| H4 [setting differs] | 0.2491 m/s; 1.0 slow | 0.0244 m/s; 0.0 slow | 0.2312 m/s; 1.0 slow | 0.0644 m/s; 0.2667 slow | 0.1529 m/s; 0.2833 slow | 0.2547 m/s; 0.9486 slow | 0.2494 m/s; 0.9468 slow |
| H5 | 0.2491 m/s; 1.0 slow | 0.0244 m/s; 0.0 slow | 0.2312 m/s; 1.0 slow | 0.0644 m/s; 0.2667 slow | 0.1529 m/s; 0.2833 slow | 0.2547 m/s; 0.9486 slow | 0.2494 m/s; 0.9468 slow |
| H6 [setting differs] | not comparable | not comparable | not comparable | not comparable | not comparable | agrees: 57 to 20, p 2.9e-05 | not shown: 104 to 84, p 0.166 |
| H7 [setting differs] | not comparable | not comparable | not comparable | not comparable | not comparable | agrees | agrees |
| H8 [setting differs] | not shown: 3 to 0, p 0.25 | not shown: 2 to 1, p 1 | not shown: 2 to 1, p 1 | not shown: 2 to 1, p 1 | not shown: 3 to 0, p 0.25 | agrees: 79 to 32, p 9e-06 | agrees: 72 to 39, p 0.00224 |
| C1 [setting differs] | opposite: 3 of 50 runs; own right 0.5068 | agrees: 40 of 50 runs; own right 0.6932 | not shown: 25 of 50 runs; own right 0.5988 | agrees: 40 of 50 runs; own right 0.6907 | agrees: 40 of 50 runs; own right 0.3201 | not comparable | not comparable |
| C3 [setting differs] | agrees: 46 to 4, p 0 | agrees: 49 to 1, p 0 | agrees: 50 to 0, p 0 | agrees: 50 to 0, p 0 | agrees: 49 to 1, p 0 | not comparable | not comparable |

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
| plain | 30 | 0.5098 | 0.500728 | 0.515961 |
| sidestep_right | 30 | 0.9085 | 0.90838 | 0.908535 |
| fragile_alone | 30 | 0.5875 | 0.500728 | 0.802062 |
| both_runnable | 30 | 0.8801 | 0.801923 | 0.908535 |
| reference_default | 30 | 0.5057 | 0.500123 | 0.514699 |
| step1_rf57_equal_speeds | 243 | 0.9309 | 0.601209 | 1.228255 |
| step1_rf57_speed_gap | 235 | 0.9334 | 0.600034 | 1.250837 |

**Speed against density** (C3; Zhang2012 reports a free speed of 1.55 ± 0.18 m/s, no difference from one-way
flow below 1.0 person/m², and a flow per metre of width that levels off from about 1.0 and peaks at 1.5 /(m·s) at
2.0 person/m²). Mean speed (m/s) and flow per metre (/(m·s)) by density bin, over every sample:

- plain: 0.0-0.25: 1.3109, 0.1639 (269); 0.25-0.5: 1.2775, 0.3785 (166); 0.5-0.75: 1.12, 0.6295 (41); 0.75-1.0: 1.0875, 0.8969 (26); 1.0-1.25: 1.0174, 1.0614 (43); 1.25-1.5: 1.0878, 1.4272 (66); 1.5-1.75: 1.0422, 1.6212 (41); 1.75-2.0: 1.0377, 1.8954 (88); 2.0-2.25: 1.0936, 2.2466 (144); 2.25-2.5: 0.9518, 2.1925 (89); 2.5-2.75: 0.8595, 2.1918 (42); 2.75-3.0: 0.4794, 1.3463 (29); 3.0-3.25: 0.4028, 1.2317 (21); 3.25-3.5: 0.3645, 1.2027 (20); 3.5-3.75: 0.3328, 1.1822 (14); 3.75-4.0: 0.2885, 1.1057 (5); 4.0-4.25: 0.3551, 1.438 (7)
- sidestep_right: 0.0-0.25: 1.3, 0.1625 (22); 0.25-0.5: 1.2713, 0.3847 (24); 0.5-0.75: 1.249, 0.7044 (20); 0.75-1.0: 1.2478, 1.0309 (13); 1.0-1.25: 1.2385, 1.2857 (58); 1.25-1.5: 1.1552, 1.5066 (23); 1.5-1.75: 1.1432, 1.7789 (18); 1.75-2.0: 1.1749, 2.1652 (65); 2.0-2.25: 1.1723, 2.4248 (199); 2.25-2.5: 1.1553, 2.6473 (138); 2.5-2.75: 1.1352, 2.8615 (18)
- fragile_alone: 0.0-0.25: 1.2629, 0.1579 (297); 0.25-0.5: 1.2246, 0.3536 (251); 0.5-0.75: 1.0525, 0.5723 (80); 0.75-1.0: 0.9613, 0.7772 (67); 1.0-1.25: 0.8751, 0.9306 (40); 1.25-1.5: 0.8487, 1.1109 (43); 1.5-1.75: 0.7468, 1.1729 (47); 1.75-2.0: 0.8071, 1.4628 (80); 2.0-2.25: 0.7859, 1.6302 (64); 2.25-2.5: 0.7797, 1.7996 (85); 2.5-2.75: 0.6865, 1.7547 (95); 2.75-3.0: 0.601, 1.6926 (83); 3.0-3.25: 0.5429, 1.658 (78); 3.25-3.5: 0.4617, 1.5254 (65); 3.5-3.75: 0.4237, 1.5059 (36); 3.75-4.0: 0.4492, 1.7178 (16)
- both_runnable: 0.0-0.25: 1.289, 0.1611 (16); 0.25-0.5: 1.2716, 0.3909 (32); 0.5-0.75: 1.2283, 0.7015 (21); 0.75-1.0: 1.1691, 0.9545 (41); 1.0-1.25: 1.165, 1.2134 (33); 1.25-1.5: 1.0806, 1.4303 (10); 1.5-1.75: 1.0735, 1.6918 (38); 1.75-2.0: 1.0957, 2.0024 (60); 2.0-2.25: 1.0819, 2.2456 (158); 2.25-2.5: 1.066, 2.4528 (177); 2.5-2.75: 1.0593, 2.6844 (48)
- reference_default: 0.0-0.25: 1.2584, 0.1573 (200); 0.25-0.5: 1.0616, 0.3077 (165); 0.5-0.75: 0.7375, 0.4095 (139); 0.75-1.0: 0.8282, 0.6745 (90); 1.0-1.25: 0.7335, 0.7854 (81); 1.25-1.5: 0.647, 0.8407 (95); 1.5-1.75: 0.7024, 1.0966 (108); 1.75-2.0: 0.753, 1.3703 (130); 2.0-2.25: 0.6974, 1.4325 (170); 2.25-2.5: 0.5739, 1.3244 (175); 2.5-2.75: 0.47, 1.2048 (138); 2.75-3.0: 0.2676, 0.7511 (86); 3.0-3.25: 0.1893, 0.5773 (69); 3.25-3.5: 0.1673, 0.5543 (46); 3.5-3.75: 0.1533, 0.5452 (14)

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
| plain | 15 | 15 | 0 | 0.5 |
| sidestep_right | 0 | 30 | 0 | 0.0 |
| fragile_alone | 11 | 19 | 0 | 0.3667 |
| both_runnable | 0 | 30 | 0 | 0.0 |
| reference_default | 21 | 9 | 0 | 0.7 |
| step1_rf57_equal_speeds | 46 | 197 | 0 | 0.1893 |
| step1_rf57_speed_gap | 59 | 176 | 0 | 0.2511 |

**The side both ways.** The corridor is symmetric about its centre line, so a rule that turns right in place of
left gives the mirror image of the left-turn rule's runs: every target but the side is the same, apart from the
baseline's random perturbation `[derived: mirror symmetry; not run]`. Which side matches Singapore is unknown.

## Left out

- **C2** (moussaid2009): At low density a two-way flow spreads almost uniformly across the street. Reason: a result of the authors' model (their Supplementary Figure 6), not an observation; under decision 6 it is not human evidence.
- **H9** (none): Walkers do not stop or back up in a head-on meeting. Reason: no study read reports stopping or backing up, and none counts them; the simulation's stops and backing up are reported, not judged.
