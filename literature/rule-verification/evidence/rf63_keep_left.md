# Keep to your own left: RF-62's agents (thinking on), against published studies

Issue #174 (RF-63), step 3 of track #55. RF-14's method and grades (`../README.md`): **Supported**,
**Partly supported**, **No evidence**, **Contradicted**; published studies only (the user's decision,
2026-10-30). Sources are keyed as in `../sources.md`. Every passage quoted is in `refs/rf63_excerpts.txt`
with its line number in the cached extract.

## The rule

From RF-63's extraction (`llm_negotiation/runs/rf63_round1_head_on_thinking/extraction_report.md`),
kept in 2 of 3 runs (`x_head_on_4fbf705e5f`):

> Walkers who must pass head-on keep to their own left and sidestep left, passing right-shoulder to
> right-shoulder.

- **Its reference (the extractor's, unchecked there):** "Singapore keep-left convention on footpaths,
  escalators and walkways (as cited by participants)", kind `local_custom`, "informal practice, not
  codified". Debrief support 0.55.
- **Fidelity:** held out 18 of 22 (0.82), the same as always left: first plans go left in 70 of 90 rows.
- Graded here as a rule about **people in Singapore**, not about the agents.

**What the agents did (RF-62, 256 design sessions, thinking on):**

| Measure | Thinking off (RF-61) | Thinking on (RF-62) |
| --- | --- | --- |
| First plans to their own left (of left or right) | 129 of 468 (0.28) | **367 of 506 (0.73)** |
| Singapore residents' first plans to their own left | 112 of 354 (0.32) | 275 of 381 (0.72) |
| Visitors from the United States' first plans to their own left | 17 of 114 (0.15) | 92 of 125 (0.74) |
| Resolved passes with both on their own left | 34 of 232 | **149 of 188** |
| Reasoning naming "keep left" / "Singapore" | 0 / 0 | 800 / 718 of 1,461 decision points |

With thinking on, a visitor from the United States keeps left as often as a resident: the agents apply
the local convention, not the person's own.

## Evidence

**A left preference has now been measured in Singapore, in one preprint.**
- [ACME2026] recorded pedestrian trajectories at NUS, among 8 sites in 5 countries. At each pair's point
  of closest approach (within 4 m), it measured where the other was relative to one's heading (section
  7.2.2; lines 1014 to 1035 of the extract):
  - "pedestrians' preferred passing side tends to align with the local driving side";
  - in Germany and the US, "people overwhelmingly pass on the right";
  - "in high-density Asian locations in Japan and Singapore, passing side tendencies become less
    obvious. While according to Miraikan and NUS's open space and wide corridor data, people tend to
    pass on the left, this observation is less pronounced in the narrow corridor data from Miraikan
    and NUS."
- The result is a figure only (Figure 17, radial bar charts; read as an image): no counts, rates or
  tests are given. The pairs include overtaking and following, not only head-on meetings, and robots
  were among the people at some sites.
- Its introduction states the convention outright ("in Singapore, Japan, and India, the left side is
  preferred", section 3.1) **with no citation**: that sentence is not evidence.

**Japan, the other left-traffic place with measurements, keeps left.**
- [Zanlungo2012]: trajectories in Osaka corridors between a shopping area and a station. "In Japan,
  where data were collected, people walk on the left side of corridors [2], and our analysis, that
  divides them according to their walking direction, confirms this tendency"; each flow's density peaks
  "closer to the left wall than to the right one".
- [Jia2019] (preprint, laboratory, Tokyo): passing an obstacle in a symmetric corridor, 76 of 128 turned
  left (Table 7: 0.53 to 0.63 by obstacle size). The authors "presume" a link with "the left-side
  driving rules and the left-side passing in subway stations in Japan". It is an obstacle, not a person.

**Whether the side follows road traffic is not settled.**
- [Moussaid2009] (France): the side is a convention, not body asymmetry and not simply car traffic's side
  (as RF-14 read it).
- [Thomas2017]: walking through a doorway, the Swiss (right-traffic) deviated right and Australians
  (left-traffic) did not; but "the effect of driving habits failed to reach statistical significance".
- [Karim2024] (abstract only): in Pakistan (left-traffic), a binomial test found "no significant
  preference for right-hand movement" (p 0.968). A left preference is not reported either.
- Measured right preferences remain where traffic keeps right: France [Moussaid2009], Beijing
  [CircleAntipode2019], Germany and the US [ACME2026]; Korea [Jung2013] (as in RF-14).

**Singapore guidance says keep left** ([MOT2024], [LTA2025], [NParks-PCN], as in RF-14). Guidance is not
a study, and is not used as evidence of what people do.

**Not found:** any study of what a visitor does in a country whose convention differs from home, which
is what the agents do in RF-62; any head-on rate for Singapore; anything in a passage as narrow as round
1's (1.75 m).

## Grade

**Partly supported.**
- **Supported in direction:** people in Singapore (open spaces, wide corridors) and in Japan (station
  corridors) tend to pass on the left, measured in [ACME2026] and [Zanlungo2012]; elsewhere the side
  follows the local convention.
- **Not shown in strength or setting:** [ACME2026] gives no rate, and finds the left tendency weaker in
  narrow corridors, the setting closest to round 1's passage. RF-62's agents keep left in about three
  first plans of four and in 149 of 188 resolved passes, which may well be stronger than people in a
  1.75 m passage. Nothing measured says a visitor adopts the local side.
- **The weakest link is that the one Singapore study is a preprint**, under review, with its result in a
  figure. Read strictly ("published studies only"), a reader may count it as not yet published; then the
  Singapore part has No evidence and the grade rests on Japan alone, still Partly supported by analogy.

## What this changes for RF-14's keep-right row

RF-14 graded keep right (thinking off) **No evidence** for Singapore and said it "would be
**Contradicted** if a study showed Singapore pedestrians keep left". [ACME2026] is such a study for open
spaces and wide corridors, though a preprint and not for narrow ones. So keep right, as a rule for
Singapore, now leans to **Contradicted** (preprint; open and wide spaces only). RF-14's own files are
left as they were; this note is the update.
