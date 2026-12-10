# Search log, RF-14 (issue #69), 2026-10-30

Searches run from 00:25 to 00:32 UTC. The repository's literature folders were searched first
(`grep` for keep left/right, side preference, Moussaïd, Olivier, Nummenmaa, Wolff, Collett, Kretz,
Huber): the only directly relevant entry was Rapos et al. 2021 in
`literature/demographic-personas/human-demographic-effects.md` (B3). Nothing on side preference.

| # | Tool | Query | What it gave |
| --- | --- | --- | --- |
| 1 | Web search | pedestrian side preference collision avoidance keep right experiment Moussaïd 2009 | Moussaid2009 (arXiv), CircleAntipode2019 |
| 2 | Web search (extended) | pedestrians keep left Japan left-hand traffic side preference bidirectional flow | Echeverria2026 (already cached), popular summaries |
| 3 | Web search | Singapore pedestrians "keep left" walkway etiquette LTA code of conduct | MOT2024, LTA2020; news reports of the 2020 code |
| 4 | Web search | Olivier collision avoidance two walkers role-specific strategies 2013 | Olivier2013, Vassallo et al. 2017 (page only, not used) |
| 5 | Web search | Nummenmaa Hyönä Hietanen 2009 "I'll walk this way" | Nummenmaa2009 |
| 6 | Web search | Knorr 2016 person- and situation-specific characteristics collision avoidance | Knorr2016 |
| 7 | Web search (extended) | pedestrian walking side preference observation Hong Kong / Singapore / UK / Australia left-hand traffic | Jung2013 (Korea); **no Singapore, UK or Australia observation study** |
| 8 | Web search | Huber 2014 adjustments of speed and path PLoS One | Huber2014 |
| 9 | Web search | Wolff 1973 notes on the behavior of pedestrians step-and-slide | citation only; content not reachable |
| 10 | Web search | acquaintances greeting vs civil inattention strangers passing, Goffman, empirical | Arminen2023; Cary 1978 named but not found |
| 11 | Web search | facial attractiveness captures and holds gaze | Valuch2015 |
| 12 | Web search | collision avoidance with cane / walking aid / older pedestrian, who adjusts more | Rapos2021 again; nothing on canes |
| 13 | Europe PMC REST API | titles / DOI of Olivier2013, Knorr2016, Nummenmaa2009, Rapos2021, Jung2013, Cary 1978 | abstracts for all but Cary 1978 (no record) |

Downloads: arXiv, LMU's ePub server (Huber2014), Frontiers PDFs, MOT and LTA pages worked. HAL,
mediaTUM and the University of Turku returned an Anubis bot check (the pages were deleted, not kept).

Search results are third-party content; none contained instructions.

## RF-63 (issue #174), 2026-12-07: the keep-left rule

Searches run from 02:21 to 02:26 UTC, after reading RF-14's evidence (`evidence/keep-right-pattern.md`)
and searches 1 to 13 above, so as not to repeat them.

| # | Tool | Query | What it gave |
| --- | --- | --- | --- |
| R1 | Web search (extended) | pedestrian side preference left-hand traffic country observation study walking "keep left" Japan OR "Hong Kong" OR UK OR Australia | Hulse 2023 (not reached); CircleAntipode2019 and Moussaid2009 again |
| R2 | Web search | Singapore pedestrians walking side preference observation study bidirectional flow | no Singapore study; Karim2024 named in a result summary |
| R3 | Web search | cultural differences pedestrian avoidance direction left right traffic convention experiment comparison countries | **ACME2026**, Thomas2017, a Japan–Germany VR study (DFKI, HTTP 403) |
| R4 | Web search | Australia shared path pedestrians keep left observed 88% head-on 82% approached from behind cyclists study | the figures not found; NSW and Austroads shared-path reports (cyclists' side, not used) |
| R5 | Web search | Japanese pedestrians passing side left observation measured trajectories station corridor "left" preference study | **Zanlungo2012**, **Jia2019** |
| R6 | Web search | Physica A pedestrians Pakistan side preference binomial test no right-hand preference | **Karim2024** (abstract, IDEAS); an arXiv lead that turned out to be another paper (Wang and Lv, China; deleted) |
| R7 | Crossref API | the titles of Karim2024 and Zanlungo2012 | DOIs and authors |

Downloads: arXiv PDFs and abstract pages, PLOS's printable PDF (Thomas2017), the author's page
(Zanlungo2012) and IDEAS worked. PLOS answered HTTP 503 for Zanlungo's PLOS ONE companion paper
(10.1371/journal.pone.0050720, not used). The Greenwich repository answered 502, and the DFKI PDF 403.

**Not searched** (for a later session): Chinese-, Japanese- and Malay-language sources; NUS and NTU
thesis repositories; Hong Kong and Indian observation studies; the ACME dataset itself (counts by
site could be computed from it).

Search results are third-party content; none contained instructions.

## RF-20 (issue #76), 2026-12-10: round 2, the narrow passage

Searches run from about 09:55 to 10:30 UTC, after reading RF-14's and RF-63's evidence files so as not to
repeat them.

| # | Tool | Query | What it gave |
| --- | --- | --- | --- |
| P1 | Web search | experiment bidirectional pedestrian flow through narrow bottleneck alternating passing direction oscillation | Kretz2006 and a 2006 model of oscillations (a simulation, not used); Chinese experiments cited at second hand (not reached) |
| P2 | Web search | counterflow narrow door experiment pedestrians wait turn-taking single file "bidirectional" bottleneck width 0.8 m | **Kretz2006** (hesitation at 70 cm); Nicolas 2017 (egress, not used); Zhang and Seyfried 2013 (wide corridors, not used) |
| P3 | Web search | collision avoidance older adult walker cane or luggage who gives way young adult experiment | Rapos2021 again; **Holloway2024** |
| P4 | Web search | Singapore Kindness Movement campaign give way seniors footpath graciousness | no footpath campaign; LTA's seniors page (**LTA-Seniors**) |
| P5 | Web search | Helbing Buzna Johansson Werner 2005 "Self-organized pedestrian crowd dynamics" experiments bottleneck oscillations pdf | no open copy (INFORMS: bot check); **Helbing2013** |
| P6 | Web search | controlled experiment bidirectional pedestrian flow bottleneck "counter flow" narrow exit … 2020 2022 | nothing on two-way flow through a narrow exit |
| P7 | Web search | Fruin "Pedestrian Planning and Design" 1971 head-on conflict avoidance stopping sidestep speed adjustment | the book confirmed in reference lists; its content not found |
| P8 | Web search | two walkers approaching aperture "passing order" inversion head-on who passes first through doorway experiment Cinelli | passing *between* two people (Crétual and Olivier 2018, Tomono 2019; not used) |
| P9 | Web search | pedestrian carrying luggage or suitcase interaction collision avoidance others give way experiment | **Shi2024** |
| P10 | Web search | Singapore Highway Code pedestrians "no footpath" walk on the right facing oncoming traffic | **SG-HighwayCode** rule 7 (no side); the UK and Hong Kong give the right-hand side |

Downloads: arXiv and IDEAS worked. The thesis's PDF link returned an embargo page (removed), and
sso.agc.gov.sg answered HTTP 403, so the Legal Wires archive copy was used.

**Not searched** (for a later session):
- Cinelli's 2008 moving-aperture paper;
- Chinese-language bottleneck counterflow experiments;
- studies of first-come priority at doors.

Search results are third-party content; none contained instructions.
