# Interim report: draft methods and results (RF-15, issue #70)

Draft text for the methods and results sections of the interim report (due 25 January 2027), covering round 1
(a head-on meeting in a corridor), the only round finished. It is written to be edited into the report, not read
as a record. Every number is from `docs/round1-results.md` (RF-9 to RF-38) or `docs/round1-results-update.md`
(RF-39 to RF-67), which name the file behind each one; check there before changing a number. Square brackets mark
what still has to be decided or filled in.

*Second version, 2026-12-08: rewritten for RF-39 to RF-67. The first version (31 October 2026) is in the git
history.*

---

## Methods

### Approach

The project asks whether a large language model (LLM) can serve as a model of how pedestrians resolve
conflicts, such as two people meeting head-on in a corridor. Following the supervisor's direction of
20 October 2026, the work proceeds in four steps. Step 1 tests whether LLM agents can resolve a conflict at all,
without being asked for a rule. Step 2 extracts the rule or pattern behind the resolutions, with the reference it
comes from. Step 3 checks the rule against published studies of human behaviour. Step 4 varies many factors of
the people involved and finds which of them actually change the decision. The work proceeds one scenario at a
time, in rounds; round 1 is a head-on meeting in a corridor.

### Step 1: LLM agents in a simulated encounter

Each of the two people is an LLM agent (`deepseek-flash`). An agent is prompted when a conflict is predicted, and
again whenever something new happens, up to six times. It is told what a person in its place would perceive:
everyone in front of it within 75° and 10 m and not hidden (after Moussaïd et al., 2011), with no fixed number of
people (after Wirth et al., 2023), what it hears from any direction, what has changed since it last looked
(including that the other person has moved over to one side), and when the two would meet. It is also told who it
is (age, gender, urgency, a cane, a suitcase, a phone, residence, a personality described in trait words) and what
it can see of the other.

The agent replies with what it is trying to do (an intent) and what it physically does (a plan of steps: a speed,
a turn or a sidestep, backing up, and when each starts and ends). It is never asked who should go first; who went
first is measured from the replay. Three conditions differ in what the agents can share: **silent** (each decides
alone, but is asked again as the encounter unfolds), **non-verbal** (each also sees the other's signals) and
**talk** (they can also speak). Signals and speech are a turn-taking exchange: the simulation pauses, one person
is asked at a time, and what they signal or say reaches the other at once. After each encounter, each agent is
asked, outside its role, what its decision was based on.

The plans are carried out in a two-dimensional pedestrian simulator. The Step 1 measure, `plan_only`, replays the
agents' own plans with no collision avoidance between them. A session counts as resolved if both people leave the
zone with no collision, no near miss and no deadlock, within the time limit. A second replay, `plan_orca`, runs
the same plans with ORCA (van den Berg et al., 2011) underneath, as a baseline. Every prompt and reply is stored,
and every replay can be rebuilt from its seed and the recorded plans.

The set-up was refined in steps, each tested on the same sessions against the one before, paired session by
session: asking again (against a single decision), telling the agent that the other has moved over, describing
the personality in trait words rather than as a behaviour, and describing everyone in view in full out to 10 m.
DeepSeek's thinking mode, in which the model reasons before it replies, was tested on the same sessions. Following
the supervisor's suggestions of November 2026, two alternatives to free steps were also tried: a menu of nine
described actions, in the agent's own frame and in an absolute frame where the walls are named by colour, and a
grid corridor of 0.4 m cells.

### Design

Sixteen two-level factors were varied in a fractional factorial design (a 2^(16−11) resolution IV fraction): the
two people's ages and genders, urgency, a mobility aid (a cane), a load (a suitcase), being distracted by a phone,
assertiveness, residence, a note of a bad memory, ethnicity, the surroundings, the time of day, perceived
attractiveness in each direction, familiarity, and which agent is person 1. The 32 cells were run on two
geometries (walking lines aligned, and 20 cm apart), each four times: 256 design sessions per condition, and 16
sessions in counterfactual pairs, in which a single factor is flipped and everything else is kept. The repeats
measure the model's own randomness.

Before the first run, a gate was fixed: the agents count as resolving the encounter if at least half of the
design sessions resolve in `plan_only`. The threshold is a judgement, not a sourced value. [Ethics: the
perceived-attractiveness and real-ethnicity factors were approved by the supervisor on 24 October 2026; no rule
may read a person's ethnicity, and a rule may read attractiveness only as a person's own view of the other.]

### Step 2: rule extraction and translation

From the resolved sessions, an extractor (the same model) was shown the outcomes as tables, including each
person's walking speed, and a sample of sessions in full, and asked for the rules behind them, with a reference
for each. It was run three times on different samples; a rule was kept if it was found in at least two runs. Each
kept rule was scored on held-out sessions against always predicting the commonest value. The kept rules were then
translated by the model into a rule format the simulator runs, and checked by running each translation on the
sessions it came from (the identity check), against plain ORCA.

### Testing in the simulation

The translated rules were run in crowds, with ORCA for every pair no rule matches, against plain ORCA on the same
seeds: a two-way flow of 50 people each way in a 4.0 m street, an opposing bottleneck, a narrow passage, and a
two-way flow in a 1.75 m corridor with 10 or 20 people each way. Whether a rule "helps" or "harms" was fixed
before any run: an exact sign test over paired seeds on severe conflicts, throughput and delay, with collisions
counted separately and any gridlock plain ORCA does not have counting as harm. A rule's verdict comes from crowds
at realistic shares of each factor (Singapore residents by age and sex; a cane by age), over 30 seeds.

### Step 3: comparison with human behaviour

The rules, their references and the factor effects were graded against published studies only. Measurable
targets were then taken from those studies (for example, the distance at which two people pass, and how early they
start to turn), each with a tolerance fixed before any rule was measured: a value within one reported standard
deviation of the study's mean, or a direction by the same sign test. A rule is promoted only if it does not harm in
a realistic crowd, is at least partly supported by the studies, and is not outside or opposite on any target that
applies to it.

### Step 4: factor analysis

For each outcome (whether the meeting resolved, who passed first, the side, whether an agent slowed, stopped,
backed up or signalled), a logistic or linear regression on the factors, with Holm's correction over every term in
the analysis. A decision tree of depth three predicted who passes first, scored on held-out sessions. Each
counterfactual pair's flip rate was compared with the noise floor, the flip rate of identical prompts. Factors
named in the agents' private reasons were compared with the factors that had a measured effect. Planned tests of
single published findings (for example, that who passes first follows walking speed, not personality) were run
beside the regressions.

---

## Results

### Can LLM agents resolve a head-on meeting? (Step 1)

Yes, in pairs. In the first runs, with one decision each, the agents resolved about half of the meetings (102 of
192 design sessions, 0.53, 95% CI 0.46 to 0.60). Neither a more detailed description of the other's position nor a
larger model helped. Being asked again did: with the same people, a single decision resolved 91 of 256 sessions
(0.36) and being asked again as the encounter unfolded 163 of 256 (0.64; Fisher p < 0.0001). Round 1 then passed
its gate clearly (123 of 192 first runs, 0.64, 95% CI 0.57 to 0.71). Telling each agent that the other had moved
over raised this to 206 of 256, describing personality in trait words to 228, and describing everyone in view in
full to 232 (0.91). Plain ORCA never resolved a session by this measure (0 of 192); it avoids collisions but always
passes within the near-miss distance.

Signals and speech did not help. Silent agents resolved 0.64 of sessions, non-verbal 0.56 and talk 0.59 (paired
p = 0.10 and 0.28 against silent). Speech carried greetings, not sides: at the first pause 4 of 499 replies named a
side, and when a side was heard the listener moved the right way in 35 of 100, fewer than a coin would.

Most failures were a "pavement dance": both people stepped aside towards the same wall. Its main cause is that
the model converts the other person's left and right wrongly, a known weakness of LLMs (at most 55.5% correct in
the FoREST benchmark). On a grid, every statement an agent made about the other's move in the other's own sides was
wrong (43 of 43), and every one in its own sides right (50 of 50). Thinking mode fixed most of this on static
questions (187 of 200 correct, against 114 of 200 without), but in the corridor it resolved less (188 of 256 against
232): its agents kept left, citing Singapore's custom, but when they did meet on the same side both switched at
once. Asking them one at a time, a second apart, restored 223 of 256. Naming the walls by colour removed the
conversion but both agents then favoured the same wall. A menu of described actions resolved less than free steps
(136 of 256), and a grid corridor more (0.87 of 272), though in the grid any fixed convention resolves every
session. About 1 decision in 11 was hallucinated (9.3%, 95% CI 5.6 to 15.1), most often a sideways move the other
had not made.

Beyond two people, the first runs gave a clear negative: groups of three or four resolved 4 to 9 of 64 meetings,
and inside a crowd the agents' plans did worse than plain ORCA in 50 of 64 encounters. These have not been run with
the refined set-up. [Decide: run them again before the report, or report them as they are.]

### What rules lie behind the resolutions? (Step 2)

The first extraction kept four rules, of which only one beat its baseline (a person who holds their ground keeps
their line), and no rule named a reference. On the refined set-up, the extractor kept a rule that beat its
baseline clearly: slow a little and step aside early for someone with a cane, a suitcase or a phone (0.71 against
0.43 on held-out sessions). It missed the strongest pattern in the data, that the faster walker passes first, which
a rule written afterwards predicts at 0.71 against 0.43. With thinking on, the extractor kept "keep left", with
Singapore's keep-left convention as its reference, taken from the agents' own debriefs: the first rule with a
reference.

Translation into the simulator's rule format lost conditions and cues. A sidestep rule lost its condition and
became "both step 0.45 m to their own right in every head-on meeting", which resolved every session it was run on
and reproduced 0.56 of the agents' outcomes, against plain ORCA's 0.24. The fragile-person rule lost its cue. Keep
left translated faithfully (both step 0.4 m to their own left from 9.8 m, in passages up to 1.8 m wide), resolving
all 34 sessions and reproducing 0.56, against plain ORCA's 0.18.

### Do the rules help in a crowd, and do they match people? (Step 3)

The right-hand sidestep helped in a realistic crowd (severe conflicts 808 to 257) and passed at a human distance
(0.91 m, within one standard deviation of 0.93 ± 0.17 m for two young adults; Rapos et al., 2021), the first
extracted rule to do so. But it starts to turn about 6.2 m away at every speed, where people start earlier the
faster they walk (Huber et al., 2014), so it is opposite on that target. The fragile-person rule gridlocked the
crowd on 1 of 30 seeds.

Keep left is partly supported for Singapore (a 2026 preprint; studies from Japan), passes at 0.80 m, and turns
earlier the faster it walks, as people do. It came closest to promotion. It applies only in passages up to 1.8 m,
so it was tested in a 1.75 m corridor with two-way flow: with 20 people each way it cut severe conflicts tenfold
(246 to 25 a seed) at about a second of delay, but with 10 each way it caused more near misses than plain ORCA on
26 of 30 seeds (73 against 61 a seed), with no collisions. Keep left without its slower walking speed, a variant made
by hand, helped in every head-on pair but harmed in the same flow. [The 10 + 10 corridor is a scenario of my design,
not from a study; the user decided on 8 December 2026 that it counts, for now.] No rule has been promoted.

Step 1's agents themselves pass at a human distance (0.93 m for two young adults). They fail one target: who passes
first. Published studies find it follows walking speed and heading, not personality (Knorr et al., 2016), but the
assertive agent and the older agent went first far more often (30 to 10 and 30 to 13). When the two walked at
different speeds, the faster went first in 173 of 177 sessions, as in the study, but plain ORCA does the same, so
the plans did not override the mechanics.

### Which factors drive the decision? (Step 4)

No factor predicted whether the meeting resolved, in any set-up. On the refined set-up the factors changed how the
agents acted: they slowed more for someone with a cane (OR 4.8, 95% CI 2.7 to 8.8) or a suitcase (OR 4.0), for
someone they knew (OR 3.6), and when older (OR 4.4), and less when in a hurry (OR 0.22). The decision tree for who
passes first did no better on held-out sessions than always guessing the commoner outcome (0.825 against 0.835),
and identical prompts changed the agents' behaviour in 0.62 of repeat pairs.

Who passes first depended on how the persona was worded. When the prompt said a person "tends to hold their
ground", the agents quoted it back and that person passed first with OR 8.4; described as "confident and
assertive", the effect shrank (37 to 5 became 28 to 14 sessions) and the trait was named in 0.5% of reasons. What the
agents say drives them now largely matches what does: load, a cane, a phone and age are named most and have
effects, while familiarity and urgency have effects but are rarely named. Real ethnicity had no effect beyond the
noise floor, and perceived attractiveness none on this set-up.

### Summary of round 1

[Draft paragraph.] An LLM can resolve a two-person head-on meeting, nine times in ten once it is asked again as the
encounter unfolds and told what the other has done. Signals and speech do not help, because the model does not
reliably convert the other person's left and right. The behaviour it shows matches people in passing distance but
not in who goes first, which follows the persona's wording rather than walking speed. The rules extracted from it
are simple conventions (sidestep right, keep left), and the best of them, keep left, has a published basis for
Singapore and matches people's passing distance and turning, but harms in one narrow two-way flow, so none has been
promoted. Groups and crowds of LLM agents did worse than ORCA in the first runs.

[For the limitations section: one model and one scenario; the 0.50 gate is a judgement; the prompt's wording acts
as a factor; the model's version changed without notice during the work; most studies are from Europe, North
America or Japan, in laboratories; the narrow-flow scenario is of my design; the model's randomness. For the
cost: about USD 12.66 on the negotiation work (USD 1.34 before RF-39), USD 12.76 with Phase 1; thinking mode was
USD 6.03 of it.]
