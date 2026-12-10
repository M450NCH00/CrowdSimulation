# Round 2 (the narrow passage): RF-20's rules, references and debriefs against published studies

Issue #76 (RF-20), task 4, step 3 of track #55. No model call, USD 0. RF-14's procedure, grades and rule
(`../README.md`):
- **Supported**, **Partly supported**, **No evidence**, **Contradicted**;
- published studies only (the user's decision, 2026-10-30);
- a rule is promoted only if it is Supported or Partly supported **and** helps in RF-18.

Sources are keyed as in `../sources.md` (section "Added in RF-20"); searches are in `../search-log.md`.
The rules are graded as rules about **people**, not about the agents.

**The setting.** Round 2 (RF-68) is a passage 0.8 m wide and 4 m long, too narrow for two people side by
side. Two walkers approach it from its two ends, in the silent condition. 33 of 128 sessions resolved;
round 2 failed its gate, and the rules were extracted from those 33 sessions by the user's decision.

## 1. The extractor's references (task 4, first part)

RF-20's three extraction runs (`llm_negotiation/runs/rf20_round2_passage/single_file_segment/runs/`) wrote
**17 references**, counting those in the raw text of rules that failed the schema. Each was stored
`unchecked`.

| Result | References | What they are |
| --- | --- | --- |
| No source given | 14 | `citation: "no known source"`. Kinds: common sense 8, none 5, habit 1. Each restates the debriefs ("courtesy", "habit") or the design ("silent condition forbids signalling") |
| **Names a source** | **3** | Checked below |

| Reference | Rule | Claim | Check | Result |
| --- | --- | --- | --- | --- |
| "Highway Code / conventional keep-left (or keep-right) walking custom", locator "general rule of the road, keep to the side you would drive on", kind `local_custom` | the first-side rule (run 2; found in 1 of 3 runs, not kept) | "in Singapore the habit is keep-left, which for a head-on encounter forces a rightward offset" | Singapore's Highway Code ([SG-HighwayCode], R 11) gives pedestrians no side. Rule 7 says only, where there is no footpath, "walk as close as possible to the edge of the road". Keep left is path guidance ([MOT2024], [LTA2025], as in RF-14), not the Highway Code. Keeping left also means passing on one's left, not a rightward offset: the claim contradicts itself | **Misattributed**: the code named does not say it, and the claim does not follow from the custom it names |
| "Fruin, Pedestrian Planning and Design", locator "chapter on walking behaviour and conflict avoidance", kind `published_study` | no stop at first (`9bbc4b7bd9`, kept) | "Pedestrians avoid head-on conflict by lateral offset and speed adjustment before stopping; stopping is a last resort" | The book exists: Fruin, J. J. (1971), Metropolitan Association of Urban Designers and Environmental Planners, New York; confirmed in later reference lists. No copy could be reached, the locator names no chapter, and no secondary source found states this claim from it | **Not verified**: real source, claim unchecked |
| "Singapore Kindness Movement, public courtesy campaigns for seniors on paths and public transport", locator "campaign messaging on graciousness towards seniors", kind `local_custom` | extra clearance (`645ea73d35`, kept) | "People in Singapore are encouraged to give older and less able pedestrians extra room on shared paths" | The Singapore Kindness Movement exists. The seniors messaging found is LTA's, for public transport: "Make space … When they're about to disembark, clear the way" ([LTA-Seniors]). No campaign about room on **paths** was found | **Partly verified**: the encouragement exists, but from LTA rather than the Kindness Movement, and for public transport rather than paths. It is guidance, not evidence of behaviour |

**Extractor references that check out as sources: 0 of 17.** One names guidance that exists but in another
setting; one names a real book whose claim could not be checked; one is misattributed. The design's hope
that the model would point to where a rule comes from (D8) holds no better than in round 1, where it was
0 of 27.

## 2. The agents' debrief sources (task 4, second part)

RF-68's 256 debriefs (`llm_negotiation/runs/rf68_round2_passage_from_ends/debriefs.jsonl`), none with a
parse error:

| | All 128 sessions | The 33 resolved sessions |
| --- | --- | --- |
| Debriefs | 256 | 66 |
| With a `source` named | **0** | **0** |
| Kind `common_sense` | 245 (0.96) | 65 |
| Kind `habit` | 7 | 1 |
| Kind `local_custom` | 2 | 0 |
| Kind `none` | 2 | 0 |
| Say no law, study or formal rule guided them | 169 | 38 |
| Mention an older person, a cane or a suitcase | 135 | 33 |
| Mention courtesy or politeness | 124 | 35 |
| Mention Singapore | 46 | 10 |
| Say keep left / keep right | 27 / 8 | 6 / 1 |

Distinct debrief sources that check out: **0 of 0**. No agent named a source. Round 2's agents lean even
more on common sense than round 1's (0.96 against 0.61).

The checkable claims made in passing:

| Claim | Debriefs | Check | Result |
| --- | --- | --- | --- |
| In Singapore people keep left on paths | 27 say keep left, most with "Singapore" | Guidance says so ([MOT2024], [LTA2025]); measured: a left tendency in open spaces and wide corridors at NUS, "less pronounced" in narrow corridors ([ACME2026], preprint) | **Verified as guidance; behaviour leans left only where wide** (as in RF-63) |
| "a general habit of keeping right in Singapore (walk on the left, **drive on the right** …)" | 1 | Singapore traffic keeps left: cyclists "ride on the left-hand edge of a roadway" (rule 29, [SG-HighwayCode]) | **Wrong** about Singapore |
| "Singapore's road rules say walk on the right side of the road where there is no footway" | 1 | Singapore's rule 7 says "as close as possible to the edge of the road", with no side ([SG-HighwayCode]). Facing traffic on the right is the UK's and Hong Kong's advice | **Not found in Singapore's rules**: another country's rule |
| Giving way and room to an older person, or one with a cane or suitcase, is courtesy | 135 mention one | Behaviour measured for age (section 3, rule A) | **Partly verified**: age yes; cane and suitcase no evidence |

**What this means.** As in round 1, neither the extractor nor the agents give a reference that checks out.
The two places where an agent states a Singapore rule, it is wrong: once about the side of the road,
once giving another country's rule.

## 3. The rules

Every kept rule of RF-20, and the one unkept rule that scored best held out. The verdicts are RF-18's from
task 5 (`llm_negotiation/runs/rf20_rounds_1_2/comparison.md`); the realistic crowd is the verdict of
record.

### A. Extra clearance (`ext_single_file_segment_645ea73d35`), kept in 2 of 3 runs

> When the other person is clearly slower, older, using a cane, pulling a suitcase, or looking at a phone,
> the other person is given extra clearance, i.e. the one giving way moves further to their side
> (0.15-0.6 m) and drops speed to about 0.3-1.0 m/s.

The format 4 translation: the older or aided person goes first; the other goes second, sidesteps 0.4 m
and slows to 0.6 m/s.

**Evidence:**
- **Age, in the open: the young person does more of the avoiding.**
  - When an older and a young adult were on a collision course, "the young adult contributed more to the
    avoidance regardless of passing order" ([Rapos2021], abstract; Canada, 17 older and 17 young adults).
  - Older adults passed closer: 0.79 m, against 0.93 m for two young adults.
- **Age, at a 90 cm aperture: the young adult also gives way.**
  - This is the setting closest to round 2: two walkers meet head-on at a 90 cm aperture and "mutually
    decide who would pass first" ([Holloway2024], thesis, abstract only; full text embargoed
    until 2027-08-28).
  - With 15 older and 15 young adults, "a greater number of inversions occurred during trials when an OA
    and YA interacted, such that … the young adults gave way to the older adult". The young adult
    "contributed more to the avoidance regardless of passing order", measured as larger changes in
    approach speed.
  - Between two people of the same age, inversions in crossing order did not differ.
  - This supports both halves of the translation: the older person tends to go first, and the young
    person adapts more by slowing.
- **Suitcase: the measured effect is on the luggage carrier's own avoidance, and small head-on.**
  - [Shi2024] (abstract; China, 168 trajectories) found luggage has "a significant impact on the minimum
    avoidance distance in vertical encounters, while head-on approaches show limited influence".
  - Nothing says others give a person with luggage more room or the way.
- **Cane, phone, "slower":** no study found of whether others give way more to them, as in RF-14.

**Grade: Partly supported.** Older people get the way and the young do more of the avoiding, measured in
the open and at an aperture like round 2's (the latter in a thesis read as an abstract). For a cane, a
phone or a suitcase there is no evidence that others give more room. That is the same grade, for the same
reason, as round 1's `x_head_on_6455ca5589`.

**RF-18:** **harms** of record (in the passage crowd it gets everyone through on 7 of 30 seeds, against
plain ORCA's 16). It is a trade-off in the two-person bottleneck. In its own sessions' replay it
resolved 22 of 24.

### B. Keep right through the stretch (`ext_single_file_segment_00c3ff905c`), kept in 2 of 3 runs

> A person keeps to their own right through the narrow stretch, sidestepping or turning right early, and
> this is the dominant move that lets the pair pass right-to-right.

**Evidence:**
- **In Singapore the measured tendency is left, and fades where it is narrow.**
  - [ACME2026] (NUS, preprint): "people tend to pass on the left" in open spaces and wide corridors;
    "this observation is less pronounced in the narrow corridor data from Miraikan and NUS".
  - No study found measures a right tendency in Singapore, or in any narrow passage there.
- **In a passage this narrow, people do not pass side by side at all.**
  - In [Kretz2006]'s bottleneck experiment (one direction only, Germany), for widths under 60 cm "typically
    only one participant at a time passed".
  - At 80 cm, participants passed "in a zipper-principle-like way: One participant rather on the left side,
    then one rather on the right side". Two at once was possible "sometimes … even … at 80 cm"; that is
    walking in the same direction, not passing someone coming the other way.
  - In two-way flow at bottlenecks, "the narrowing is often passed by groups of people in an oscillatory
    way rather than one by one" ([Helbing2013], review, citing the experiments of Helbing et al. 2005).
  - So the side a person keeps matters less than who waits.

**Grade: No evidence** for keeping right, with the evidence leaning against it twice:
- the side measured in Singapore is left, though weaker where narrow;
- in a passage this narrow, people take turns rather than pass each other.

As in RF-63's note on round 1's keep right, it leans to Contradicted as a rule for Singapore, on a
preprint and on wide spaces only.

**RF-18:** **harms** (no passage-crowd run completes). It resolves none of its own 24 sessions in the
replay.

### C. No stop or back-up in the first plan (`ext_single_file_segment_9bbc4b7bd9`), kept in 2 of 3 runs

> People do not stop or back up on their first plan; they slow (or keep their speed) and sidestep,
> resolving the conflict by one of them giving way later in the encounter.

**Evidence:**
- **For two people, adapting speed on the approach is what is measured.**
  - At the 90 cm aperture the avoidance is measured as "adaptations in their approach speed"
    ([Holloway2024], abstract).
  - In the open, people adjust both speed and path and rarely stop ([Huber2014], [Moussaid2009],
    [Olivier2013], as in RF-14).
- **In a stream at a bottleneck, people do wait.**
  - Helbing's account of oscillating flow has "waiting, 'pushy' pedestrians" on one side until the
    "pressure difference" is enough "to stop the flow and turn the passing direction" ([Helbing2013]).
  - At 70 cm, participants hesitated and communicated about who would pass ([Kretz2006]).
- **Not shown:** the first plan specifically. No study separates what a person does first from what they
  do later.

**Grade: Partly supported** (consistent, indirect), as round 1's `x_head_on_0ecc2d1a6e` was. People slow
rather than stop when two meet at a narrow gap. In a stream someone must eventually wait, which the
rule's "giving way later" leaves open.

**RF-18:** not run; it was left out because its translation lost the sidestep.

### D. No signal in the silent condition (`ext_single_file_segment_a47cdbdbf9`), kept in 3 of 3 runs

> Speech and signalling are not used in the silent condition, and even where allowed they were not what
> resolved the conflict; people relied on movement alone.

**Not graded.** The first half restates the experiment's design; the condition forbids signals. On the
second half:
- [Kretz2006] found participants "did not need to communicate before passage" at every width except
  70 cm, where it is not obvious that only one can pass.
- [Helbing2013] says oscillating flow "can even occur in the absence of communication, although it may be
  involved in reality".

Read in that light, a 0.8 m passage met by two people is close to the width where Kretz's participants
did communicate.

### E. Who passes first (not kept: found in 1 of 3 runs, best held out at 0.83 against 0.50)

> The person who is younger and unobstructed yields space to an older person or a person with a cane or a
> large suitcase …

and, in another run,

> … who passes first is decided by who slows earlier and by the setback (the person who entered the
> stretch first gets through first).

**Evidence:**
- **The older person going first is what [Holloway2024] found at a 90 cm aperture** (abstract).
- **First-come at a passage:** no study found.

**Grade, for the record only: Partly supported** (age yes; cane, suitcase and first-come no evidence).
It is not a kept rule, so not a candidate for promotion. It is worth noting for task 6: the extractor
found this rule only once, yet it matches a measured human result best.

## 4. Summary and promotion

| Rule | Grade | RF-18 verdict of record (task 5) | Key source | Promote? |
| --- | --- | --- | --- | --- |
| A. Extra clearance (`645ea73d35`) | **Partly supported** (age yes, at an aperture too; cane, suitcase, phone no evidence) | **harms** | Holloway2024, Rapos2021; Shi2024 | **No**: does not help |
| B. Keep right (`00c3ff905c`) | **No evidence**, leaning to Contradicted | **harms** | ACME2026, Kretz2006, Helbing2013 | **No** |
| C. No stop at first (`9bbc4b7bd9`) | **Partly supported** (consistent, indirect) | not run (translation lost the sidestep) | Holloway2024, Helbing2013, RF-14's | **No**: not run |
| D. No signal (`a47cdbdbf9`) | **Not graded** (restates the design) | not expressible | Kretz2006 | **No** |
| E. Who passes first (not kept) | Partly supported (age only), for the record | not translated | Holloway2024 | not a candidate |

**No round 2 rule is promoted.** Two are Partly supported, but neither helps in RF-18: extra clearance
harms in the passage crowd, and no stop at first was not run.

## 5. What round 2 adds

1. **The model still names no source, and the sources it names do not check out:**
   - the extractor's three named references are misattributed, unverifiable, and guidance from another
     setting;
   - the agents name none, and their two Singapore "rules" are wrong.
2. **The best-supported part of round 2 is about age, not about sides.** At a gap as narrow as round 2's,
   the young give way to the old and slow more ([Holloway2024]). The agents' extra-clearance rule and the
   unkept who-passes-first rule both say this.
3. **What people do at a narrow passage, the agents' rules leave out.** In streams, people take turns in
   groups ([Helbing2013]), and someone waits. Every kept rule moves people aside and keeps them walking.
   That fits task 5's result: every rule gridlocks the passage crowd more than plain ORCA does.

## Limits

- **Holloway2024 is a thesis read as an abstract only.** The full text is embargoed until
  2027-08-28, and a thesis is not peer-reviewed in the way a journal article is.
- **Others were read as abstracts too:** Rapos2021 and Shi2024. Helbing et al. 2005's experiments are
  cited through Helbing2013's review; their own paper was behind a bot check.
- **ACME2026 is a preprint;** see RF-63 on reading it strictly.
- **The bottleneck experiments are not two-person head-on meetings:** Kretz2006 is one-directional,
  and Helbing's is about streams.
- **Grades are one reader's judgment** from one session's searches (`../search-log.md`, "RF-20").
