# Sources for RF-14 (issue #69), round 1

Every source the evidence files cite, with what was read and where the copy is. "Read" says how much
of the source was seen: **full text** (PDF cached and searched), **abstract** (from Europe PMC's API,
cached as JSON), or **page** (an official web page, cached as HTML). Claims taken from an abstract
are marked so in the evidence files; nothing beyond the abstract is claimed for those.

Access notes: HAL, mediaTUM and the University of Turku's portal answered with a bot check (Anubis)
on 2026-10-30, so Olivier et al. 2013, Knorr et al. 2016 and Nummenmaa et al. 2009 were read from
Europe PMC's abstracts instead. Each can be fetched in a browser in minutes.

| Key | Source | Read | Cached copy |
| --- | --- | --- | --- |
| [Moussaid2009] | Moussaïd, M., Helbing, D., Garnier, S., Johansson, A., Combe, M., Theraulaz, G. (2009). Experimental study of the behavioural mechanisms underlying self-organization in human crowds. *Proc. R. Soc. B* 276(1668), 2755–2762. doi:10.1098/rspb.2009.0405. Experiments in France, 40 participants aged 18–30. | full text (arXiv 0908.3131) | `refs/rf14_moussaid2009_side_preference.pdf`, `.txt`; Crossref `refs/rf14_moussaid2009_crossref.json` |
| [Olivier2013] | Olivier, A.-H., Marin, A., Crétual, A., Berthoz, A., Pettré, J. (2013). Collision avoidance between two walkers: role-dependent strategies. *Gait & Posture* 38(4), 751–756. doi:10.1016/j.gaitpost.2013.03.017. Laboratory, France. | abstract | `refs/rf14_olivier2013_epmc.json` |
| [Knorr2016] | Knorr, A. G., Willacker, L., Hermsdörfer, J., Glasauer, S., Krüger, M. (2016). Influence of person- and situation-specific characteristics on collision avoidance behavior in human locomotion. *J. Exp. Psychol.: Hum. Percept. Perform.* 42(9), 1332–1343. doi:10.1037/xhp0000223. Laboratory, Germany. | abstract | `refs/rf14_knorr2016_epmc.json` |
| [Huber2014] | Huber, M., Su, Y.-H., Krüger, M., Faschian, K., Glasauer, S., Hermsdörfer, J. (2014). Adjustments of speed and path when avoiding collisions with another pedestrian. *PLoS ONE* 9(2), e89589. doi:10.1371/journal.pone.0089589. Laboratory, Germany. | full text | `refs/rf14_huber2014_speed_path.pdf`, `.txt` |
| [Rapos2021] | Rapos, V., Cinelli, M. E., Grunberg, R., Bourgaize, S., Crétual, A., Olivier, A.-H. (2021). Collision avoidance behaviours between older adult and young adult walkers. *Gait & Posture* 88, 210–215. doi:10.1016/j.gaitpost.2021.05.033. Laboratory, Canada; 17 older (68 ± 3 years) and 17 young (23 ± 2) adults. Already in `literature/demographic-personas/human-demographic-effects.md` (B3). | abstract | `refs/rf14_rapos2021_epmc.json`; Crossref `refs/cr_olderyoung.json` |
| [Nummenmaa2009] | Nummenmaa, L., Hyönä, J., Hietanen, J. K. (2009). I'll walk this way: eyes reveal the direction of locomotion and make passersby look and go the other way. *Psychological Science* 20(12), 1454–1458. doi:10.1111/j.1467-9280.2009.02464.x. Eye tracking, animated walker, Finland. | abstract | `refs/rf14_nummenmaa2009_epmc.json` |
| [Arminen2023] | Arminen, I. A. T., Heino, A. S. M. (2023). Civil inattention—On the sources of relational segregation. *Frontiers in Sociology* 8, 1212090. doi:10.3389/fsoc.2023.1212090. Video of passers-by, Helsinki. Operationalises Goffman's civil inattention. | full text | `refs/rf14_arminen2023_civil_inattention.pdf`, `.txt` |
| [Valuch2015] | Valuch, C., Pflüger, L. S., Wallner, B., Laeng, B., Ansorge, U. (2015). Using eye tracking to test for individual differences in attention to attractive faces. *Frontiers in Psychology* 6, 42. doi:10.3389/fpsyg.2015.00042. Laboratory, photographs, Austria. | full text | `refs/rf14_valuch2015_attractiveness_gaze.pdf`, `.txt` |
| [Echeverria2026] | Echeverría-Huarte, I., Feliciani, C., Shi, Z., Nishinari, K., Sánchez, A., Garcimartín, A., Zuriguel, I. (2026). Individual locomotor bias drives counterclockwise motion in pedestrian crowds. *Nature Communications*. doi:10.1038/s41467-026-73713-w. Experiments in Spain and Japan, with a questionnaire on avoidance direction in Japan. | page (full text HTML) | `refs/echeverria2026_locomotor_bias.html` (cached before this issue) |
| [Jung2013] | Jung, H. S., Jung, H. S. (2013). Survey of Korean pedestrians' natural preference for walking directions. *Applied Ergonomics* 44(6), 1015–1023. doi:10.1016/j.apergo.2013.04.003. Observation in 10 situations and a survey of 600, Korea. | abstract | `refs/rf14_korea2013_epmc.json` |
| [CircleAntipode2019] | Authors at HKUST and Beijing Jiaotong University (2019). Go left or right? Explore the side preference behavior with circle antipode experiments. arXiv 1912.10870. 64 participants, 960 samples, Beijing, December 2017. `[preprint]` | full text | `refs/rf14_circle_antipode2019.pdf`, `.txt` |
| [MOT2024] | Ministry of Transport, Singapore (12 November 2024). Written reply to Parliamentary Question on community standards to improve etiquette for motorised and non-motorised users and pedestrians in public places. **Official guidance, not a study.** | page | `refs/rf14_mot_pq_footpaths.html` |
| [LTA2025] | Land Transport Authority, Singapore (8 September 2025). Everyone plays a part in creating a safe environment (media reply): "pedestrians are to keep left unless overtaking". **Official guidance, not a study.** | page | `refs/rf14_lta_trial_2025.html` |
| [NParks-PCN] | National Parks Board, Park Connector Network, "Learn the etiquette" (page as fetched 2026-10-30): signs "Keep left, except when overtaking" and "Stay on track and keep to the left of your designated path". **Official guidance, not a study.** | page | `refs/rf14_nparks_pcn_etiquette.html` |
| [LTA2020] | Land Transport Authority, Singapore (August 2020). Path safety a shared responsibility (media reply: four safety tips for pedestrians added to the Code of Conduct). **Official guidance, not a study.** | page | `refs/rf14_lta_path_safety_2020.html` |

Cited from the repository, not fetched again: RF-10's screen (`llm_negotiation/runs/rf10_round1_head_on/screen_report.md`),
RF-11's extraction (`llm_negotiation/runs/rf11_round1_head_on/extraction_report.md`), RF-31's translation
(`llm_negotiation/runs/rf31_round1_head_on/translation_report.md`), RF-18 and RF-33's evaluation
(`llm_negotiation/runs/rf18_round1_realistic/evaluation_report.md`).

**Under the user's decision of 2026-10-30 (published studies only)**, the two Singapore government pages
are not evidence of how people behave. They are cited only for what is *advised*, which is what the
agents' "keep left in Singapore" debriefs claim.

## Looked for, not found

- A published study of which side pedestrians keep in **Singapore** (or Malaysia, Hong Kong, the UK or
  Australia, other left-driving places) by observation. None found in two searches (`search-log.md`).
- A study of whether people give way more to someone with a **cane**, a **suitcase** or a **phone**.
  None found; Rapos2021 is about age only.
- A study counting how often pedestrians **stop or back up** in head-on meetings outside the laboratory.
- A study measuring **signalling (nods, waves) between acquaintances and strangers** when passing.
  Cary (1978), "Does civil inattention exist in pedestrian passing?", is the classic test; it is not
  in Europe PMC and was not fetched.
- Wolff (1973), "Notes on the behavior of pedestrians" (in *People in Places*), a book chapter: its
  citation was confirmed, its content was not read.

## Added in RF-63 (issue #174, 2026-12-07): the keep-left rule

Passages cited are in `refs/rf63_excerpts.txt`, with their line numbers in each cached extract. "Full
text" means the PDF was cached, extracted and searched; Figure 17 of ACME was also read as an image.

| Key | Source | Read | Cached copy |
| --- | --- | --- | --- |
| [ACME2026] | Marpally, S. R., Wang, A., et al. (38 authors), Soh, H. (2026). ACME: A Multi-Cultural, Multi-Embodiment Social-Navigation Dataset. arXiv 2607.21964v1, 24 July 2026; under review at *IJRR*. Trajectories at 8 sites in 5 countries, among them the National University of Singapore (NUS) and Miraikan (Tokyo). CC BY 4.0. `[preprint]` | full text, and Figure 17 as an image | `refs/rf63_acme2026.txt`, `_abs.html` (tracked); `.pdf` (22 MB, local) |
| [Zanlungo2012] | Zanlungo, F., Chigodo, Y., Ikeda, T., Kanda, T. (2013). Experimental study and modelling of pedestrian space occupation and motion pattern in a real world environment. In *Pedestrian and Evacuation Dynamics 2012*, Springer, pp. 289–304. doi:10.1007/978-3-319-02447-9_24. Trajectories in corridors between a shopping area and a station, Osaka. | full text (author copy, zanlungo.github.io) | `refs/rf63_zanlungo2012.pdf`, `.txt` (local); Crossref `refs/rf63_zanlungo2012_crossref.json` |
| [Jia2019] | Jia, X., Feliciani, C., Yanagisawa, D., Nishinari, K. (2019). Experimental study on the evading behavior of individual pedestrians when confronting with an obstacle in a corridor. arXiv 1905.06173v1. Laboratory, University of Tokyo, 4 November 2017. `[preprint]` | full text | `refs/rf63_evading2019.pdf`, `.txt` (local) |
| [Thomas2017] | Thomas, N. A., Churches, O., White, I., Mohr, C., Schrag, Y., Obucina, S., Nicholls, M. E. R. (2017). An investigation of left/right driving rules on deviations while walking. *PLoS ONE* 12(10), e0186171. doi:10.1371/journal.pone.0186171. Australia (n = 36) and Switzerland (n = 34), walking through a doorway. CC BY 4.0. | full text | `refs/rf63_thomas2017.pdf`, `.txt` (tracked) |
| [Karim2024] | Karim, R., Song, W. (Crossref: "Weiguo, Song"), Rasa, A. R., Khan, M. A., Bilintoh, N. D. (2024). Comparative study of multidirectional pedestrian flows: Insights and dynamics. *Physica A* 652, 130053. doi:10.1016/j.physa.2024.130053. Pakistan and China. | abstract | `refs/rf63_karim2024_ideas.html` (local); Crossref `refs/rf63_karim2024_crossref.json` |

Not reached: Hulse et al. (2023), *Transportation Research Part F* 93, 34–54 (the University of
Greenwich repository answered HTTP 502 twice on 2026-12-07). A search summary says it cites an
Australian observation of pedestrians keeping left (82% approached from behind, 88% head-on); neither
the sentence nor its source was seen, so neither is used.

## Added in RF-20 (issue #76, 2026-12-10): round 2, the narrow passage

Used in `evidence/rf20_round2_passage.md`. Cached copies are in `refs/rf20_*`.

| Key | Source | Read | Cached copy |
| --- | --- | --- | --- |
| [Holloway2024] | Holloway, T. (2024). *Mutual avoidance behaviours when passing through an aperture: A lifespan approach*. Theses and Dissertations (Comprehensive) 2687, Wilfrid Laurier University. https://scholars.wlu.ca/etd/2687. Laboratory, Canada: 15 older (69.9 years) and 15 young (23.1) adults meeting head-on at a 90 cm aperture. **A thesis; full text embargoed until 2027-08-28.** | abstract | `refs/rf20_wlu_etd2687.html` |
| [Kretz2006] | Kretz, T., Grünebohm, A., Schreckenberg, M. (2006). Experimental study of pedestrian flow through a bottleneck. *J. Stat. Mech.* P10014. arXiv physics/0610077. One-directional flow through bottlenecks 40 to 160 cm wide, Germany. | full text | `refs/rf20_kretz2006_bottleneck.pdf`, `.txt` |
| [Helbing2013] | Helbing, D., Johansson, A. (2013). Pedestrian, crowd, and evacuation dynamics. arXiv 1309.1609 (first in *Encyclopedia of Complexity and Systems Science*, Springer, 2009). A review; its bottleneck oscillations cite Helbing, Buzna, Johansson, Werner (2005), *Transportation Science* 39(1), 1–24, which was not reached (bot check). | full text | `refs/rf20_helbing_review2013.pdf`, `.txt` |
| [Shi2024] | Shi, Z., Zhang, J., Shang, Z., Song, W. (2024). Collision avoidance behaviours of luggage-laden pedestrians. *Physica A* 639. Experiments, China, 168 trajectories. | abstract | `refs/rf20_shi2024_luggage_ideas.html` |
| [SG-HighwayCode] | Highway Code (R 11), Road Traffic Act, Singapore, as revised to S 656/2024; rule 7 (walking along the road), rule 29 (ride on the left-hand edge). Copy from Singapore Statutes Online as archived by Legal Wires (sso.agc.gov.sg answered HTTP 403). **A code of conduct, not a study.** | page | `refs/rf20_sg_highway_code.html` |
| [LTA-Seniors] | Land Transport Authority, Singapore. "3 ways our commute is getting kinder" (Connect e-newsletter; page as fetched 2026-12-10): "Make space … clear the way" for seniors on public transport. **Guidance, not a study.** | page | `refs/rf20_lta_kinder_commute.html` |

Named by RF-20's extractor and not reached: Fruin, J. J. (1971), *Pedestrian Planning and Design*,
Metropolitan Association of Urban Designers and Environmental Planners, New York (a book; its existence was
confirmed in reference lists, its content was not read).
