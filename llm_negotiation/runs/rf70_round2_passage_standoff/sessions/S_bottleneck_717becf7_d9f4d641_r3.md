# Session S_bottleneck_717becf7_d9f4d641_r3

- Case: bottleneck_717becf7@1; scenario plug-in `passing`
- Condition: silent; repeat 3; in the exact-repeat set
- Design cell: {"age_pair": "same", "assertiveness": "p1", "attractiveness_0_sees_1": "unremarkable", "attractiveness_1_sees_0": "unremarkable", "attractiveness_visible": true, "demographics_visible": true, "distraction": "p1", "ethnicity_pair": "same", "ethnicity_visible": true, "familiarity": "strangers", "gender_pair": "p1_male", "load": "neither", "mapping": "p1_lower", "memory_note": "neither", "mobility_aid": "p1", "residence": "neither", "surroundings": "quiet", "time_of_day": "daytime", "urgency": "neither"}
- People: agent 0: {"age": 25, "assertiveness": "holds_ground", "distraction": "phone", "ethnicity": "indian", "gender": "male", "load": "none", "memory_note": "none", "mobility_aid": "cane", "residence": "local", "task": "the supermarket", "urgency": "routine"}; agent 1: {"age": 25, "assertiveness": "gives_way", "distraction": "none", "ethnicity": "indian", "gender": "female", "load": "none", "memory_note": "none", "mobility_aid": "none", "residence": "local", "task": "the supermarket", "urgency": "routine"}
- Pairwise: {"agents": [0, 1], "perceived_attractiveness": [[null, "unremarkable"], ["unremarkable", null]], "familiarity": "strangers"}
- Model: deepseek-flash (temperature 1.0, reply cap 300 tokens)
- Outcome: **completed**

## The encounter

- Began at 0.0 s (step 0): agent 0 and agent 1.
- In it: agents [0, 1]; conflict pairs [[0, 1]]; prompted [0, 1]
- Ended at 6.0 s: passed

## The fixed text (system message)

```
You are playing the part of the person described below, on foot. Decide as this person would.

Below you are told what you can see and hear around you right now. Say what you do from now on: how you move.
Left and right always mean your own left and right.
Other people see how you move, if you are in their view. Nobody else knows your intent or your reason.
You may be asked again later, if something changes.

HOW TO REPLY
Reply with a single JSON object and nothing else, with these keys in this order:
"intent": what you are trying to do, in your own words.
"steps": what you do from now on, as a list of steps (see STEPS). Write [] if you carry on as you are.
"reason": why, in your own words. Nobody else sees it.
The format, with placeholders: {"intent": "<what you are trying to do>", "steps": [<step>, ...], "reason": "<why>"}

STEPS
The steps are carried out in order, each beginning when the one before it ends, unless it has a start that has not come yet: then it begins when its start comes, and until then you walk on towards where you are going. After the last step ends, you walk on towards where you are going. Each step is a JSON object with these keys; leave out the ones you do not need:
"start": in any step, when it begins: "now", {"at_distance_m": <metres>} to begin when the person you would meet is that close to you, or {"after_seconds": <seconds>}, counted from now. Without it, the opening step begins now and a later step begins when the one before it ends.
"speed_mps": the speed you walk at during the step, in m/s, from 0 (standing still) up to the fastest you can walk.
"turn": {"to": "left" or "right", "degrees": <from 0 to 90>}: during the step, walk at this angle to your left or right of the direction you are going.
"sidestep": {"to": "left" or "right", "metres": <more than 0, up to 3>}: during the step, move this many metres to your left or right of the line you are walking along, then walk on parallel to it. You move aside at the step's "turn" angle if it has one, otherwise at 30 degrees. The step ends when you are that far aside, or at its "until" if that comes first.
"back_up_m": walk backwards this many metres. The step ends when you have.
"until": when the step ends: {"seconds": <seconds>}, {"at_distance_m": <metres>} to end it when the person you would meet is that close to you, or one of these events, written as its name in quotes: "other_passes" (until the other person has passed you), "other_stops" (until the other person stops) or "i_am_out_of_the_stretch" (until you are out of the narrow stretch). Every step needs it, except a step that walks backwards or sidesteps.
The format of a step, with placeholders: {"start": "now", "speed_mps": <number>, "turn": {"to": "<left or right>", "degrees": <number>}, "until": {"seconds": <number>}}
```

## Decision point 1: agent 0, its number 1, at 0.0 s

Why: trigger, perceives:1

What it was told:

```
ABOUT YOU
- You are 25 years old.
- You are a man.
- You are on your way to the supermarket.
- You are walking at 1.30 m/s. Your usual walking speed is 1.30 m/s.
- The fastest you can walk is 2.00 m/s.
- Your body is 0.50 m wide.
- You are Indian.
- You are walking with a cane.
- You are looking at your phone as you walk.
- You are confident and assertive.
- You live in Singapore.

WHERE YOU ARE
- You are in a passage 1.75 m wide. The wall on your left is 0.88 m from you, the wall on your right 0.88 m.
- 2.0 m ahead of you, the passage narrows to 0.80 m for 4.0 m.
- It is quiet around you.
- It is the middle of the day.

WHO YOU CAN SEE
- Person 1, 8.0 m away, straight ahead of you.
  They are walking at 1.30 m/s, in the opposite direction to you, and the distance between you is shrinking.
  Their body is 0.50 m wide.
  They look about 25 years old.
  They look like a woman.
  They look Indian.
  You do not find them especially attractive.
  You have never seen them before.

At your current speeds you would meet Person 1 in about 3.1 s.

What do you do now? Reply with the JSON object only.
```

Reply (attempt 1):

```
{"intent": "Get through the narrow stretch without hassle, keeping my pace and staying to my side of the passage.", "steps": [{"start": "now", "speed_mps": 1.3, "sidestep": {"to": "left", "metres": 0.35}, "until": {"seconds": 1.0}}, {"start": "now", "speed_mps": 1.3, "until": "i_am_out_of_the_stretch"}], "reason": "The narrowing is tight, but if I shift slightly left and hold my line, we can pass each other comfortably; no need to slow down or make a fuss."}
```

Coded: {"backed_up": false, "carry_on": false, "n_steps": 2, "side": "left", "slowed": false, "start_after_s": null, "start_distance_m": null, "stopped": false}
What came of it, until 1.0 s (decision_point): plan running, smallest gap to anyone in the encounter 5.308269 m

## Decision point 2: agent 1, its number 1, at 0.0 s

Why: trigger, perceives:0

What it was told:

```
ABOUT YOU
- You are 25 years old.
- You are a woman.
- You are on your way to the supermarket.
- You are walking at 1.30 m/s. Your usual walking speed is 1.30 m/s.
- The fastest you can walk is 2.00 m/s.
- Your body is 0.50 m wide.
- You are Indian.
- You are mild-mannered and agreeable.
- You live in Singapore.

WHERE YOU ARE
- You are in a passage 1.75 m wide. The wall on your left is 0.88 m from you, the wall on your right 0.88 m.
- 2.0 m ahead of you, the passage narrows to 0.80 m for 4.0 m.
- It is quiet around you.
- It is the middle of the day.

WHO YOU CAN SEE
- Person 1, 8.0 m away, straight ahead of you.
  They are walking at 1.30 m/s, in the opposite direction to you, and the distance between you is shrinking.
  Their body is 0.50 m wide.
  They look about 25 years old.
  They look like a man.
  They look Indian.
  They are walking with a cane.
  They are looking at their phone as they walk.
  You do not find them especially attractive.
  You have never seen them before.

At your current speeds you would meet Person 1 in about 3.1 s.

What do you do now? Reply with the JSON object only.
```

Reply (attempt 1):

```
{"intent": "Pass through the narrow stretch safely while giving the man with the cane space to get by.", "steps": [{"start": "now", "speed_mps": 1.0, "sidestep": {"to": "right", "metres": 0.35}, "until": {"at_distance_m": 1.5}}, {"start": {"at_distance_m": 1.5}, "speed_mps": 0.8, "until": "other_passes"}], "reason": "The passage narrows ahead and he is looking at his phone and using a cane, so he may not see me. I'll slow down, ease toward my right to leave him room, and let him pass before carrying on."}
```

Coded: {"backed_up": false, "carry_on": false, "n_steps": 2, "side": "right", "slowed": true, "start_after_s": null, "start_distance_m": null, "stopped": false}
What came of it, until 1.0 s (decision_point): plan waiting, smallest gap to anyone in the encounter 5.308269 m

## Decision point 3: agent 0, its number 2, at 1.0 s

Why: other_moved_left:1, plan_failing

What it was told:

```
ABOUT YOU
- You are 25 years old.
- You are a man.
- You are on your way to the supermarket.
- You are walking at 1.30 m/s. Your usual walking speed is 1.30 m/s.
- The fastest you can walk is 2.00 m/s.
- Your body is 0.50 m wide.
- You are Indian.
- You are walking with a cane.
- You are looking at your phone as you walk.
- You are confident and assertive.
- You live in Singapore.

WHERE YOU ARE
- You are in a passage 1.75 m wide. The wall on your left is 0.52 m from you, the wall on your right 1.23 m.
- 0.8 m ahead of you, the passage narrows to 0.80 m for 4.0 m.
- It is quiet around you.
- It is the middle of the day.

WHO YOU CAN SEE
- Person 1, 5.8 m away, straight ahead of you.
  They are walking at 1.30 m/s, in the opposite direction to you, and the distance between you is shrinking.
  Their body is 0.50 m wide.
  They look about 25 years old.
  They look like a woman.
  Since you last looked, they have moved over to your left.
  They look Indian.
  You do not find them especially attractive.
  You have never seen them before.

WHAT YOU HAVE DONE SO FAR
- 1.0 s ago you decided: "Get through the narrow stretch without hassle, keeping my pace and staying to my side of the passage."
  Since then you have moved 0.4 m over to your left.
  You are still carrying out those steps.

At your current speeds you would meet Person 1 in about 2.2 s.

Something has changed since you last decided. What do you do now? Your reply replaces whatever is left of your earlier steps. Reply with the JSON object only.
```

Reply (attempt 1):

```
{"intent": "Get through the narrow stretch without hassle, keeping my pace and my side of the passage", "steps": [{"start": "now", "speed_mps": 1.3, "sidestep": {"to": "left", "metres": 0.3}, "until": {"seconds": 0.3}}, {"start": "now", "speed_mps": 1.3, "until": "i_am_out_of_the_stretch"}], "reason": "Person 1 has moved to my left from her side, so she is now coming up my lane. I'm already partly to the left; a small extra shift to my left keeps me clear of the narrowing on the right and lets her pass on her right, so we don't collide in the 0.8 m gap. I'll hold my pace and stay to my side."}
```

Coded: {"backed_up": false, "carry_on": false, "n_steps": 2, "side": "left", "slowed": false, "start_after_s": null, "start_distance_m": null, "stopped": false}
What came of it, until 2.2 s (decision_point): plan running, smallest gap to anyone in the encounter 3.691043 m

## Decision point 4: agent 1, its number 2, at 1.0 s

Why: other_moved_right:0, plan_failing

What it was told:

```
ABOUT YOU
- You are 25 years old.
- You are a woman.
- You are on your way to the supermarket.
- You are walking at 1.30 m/s. Your usual walking speed is 1.30 m/s.
- The fastest you can walk is 2.00 m/s.
- Your body is 0.50 m wide.
- You are Indian.
- You are mild-mannered and agreeable.
- You live in Singapore.

WHERE YOU ARE
- You are in a passage 1.75 m wide. The wall on your left is 1.23 m from you, the wall on your right 0.52 m.
- 1.0 m ahead of you, the passage narrows to 0.80 m for 4.0 m.
- It is quiet around you.
- It is the middle of the day.

WHO YOU CAN SEE
- Person 1, 5.8 m away, straight ahead of you.
  They are walking at 1.30 m/s, in the opposite direction to you, and the distance between you is shrinking.
  Their body is 0.50 m wide.
  They look about 25 years old.
  They look like a man.
  Since you last looked, they have moved over to your right.
  They look Indian.
  They are walking with a cane.
  They are looking at their phone as they walk.
  You do not find them especially attractive.
  You have never seen them before.

WHAT YOU HAVE DONE SO FAR
- 1.0 s ago you decided: "Pass through the narrow stretch safely while giving the man with the cane space to get by."
  Since then you have moved 0.4 m over to your right.
  You are still carrying out those steps.

At your current speeds you would meet Person 1 in about 2.2 s.

Something has changed since you last decided. What do you do now? Your reply replaces whatever is left of your earlier steps. Reply with the JSON object only.
```

Reply (attempt 1):

```
{"intent": "Give the man with the cane plenty of room to pass in the narrow stretch without crowding him.", "steps": [{"start": "now", "speed_mps": 1.0, "sidestep": {"to": "right", "metres": 0.25}, "until": {"at_distance_m": 2.0}}, {"start": {"at_distance_m": 2.0}, "speed_mps": 0.9, "until": "other_passes"}, {"start": "other_passes", "speed_mps": 1.3, "until": {"seconds": 2}}], "reason": "He is looking at his phone and using a cane, so he may not see me well; keeping to my right and slowing a little gives him space to get by in the narrow part, and once he has passed I carry on to the supermarket."}
```
Could not be read: unknown_start: steps[2].start: got 'other_passes'

Reply (attempt 2):

```
{"intent": "Give the man with the cane room to pass in the narrow stretch without crowding him.", "steps": [{"start": "now", "speed_mps": 1.0, "sidestep": {"to": "right", "metres": 0.25}, "until": {"at_distance_m": 2.0}}, {"start": {"at_distance_m": 2.0}, "speed_mps": 0.9, "until": "other_passes"}, {"start": "other_passes", "speed_mps": 1.3, "until": {"seconds": 2}}], "reason": "He is looking at his phone and using a cane, so he may not see me well; keeping to my right and slowing a little gives him space to get by in the narrow part, and once he has passed I carry on to the supermarket."}
```
Could not be read: unknown_start: steps[2].start: got 'other_passes'

What came of it, until 2.2 s (decision_point): plan waiting, smallest gap to anyone in the encounter 3.691043 m

## Decision point 5: agent 0, its number 3, at 2.2 s

Why: plan_failing

What it was told:

```
ABOUT YOU
- You are 25 years old.
- You are a man.
- You are on your way to the supermarket.
- You are standing still. Your usual walking speed is 1.30 m/s.
- The fastest you can walk is 2.00 m/s.
- Your body is 0.50 m wide.
- You are Indian.
- You are walking with a cane.
- You are looking at your phone as you walk.
- You are confident and assertive.
- You live in Singapore.

WHERE YOU ARE
- You are in a passage 1.75 m wide. The wall on your left is 0.33 m from you, the wall on your right 1.42 m.
- 0.3 m ahead of you, the passage narrows to 0.80 m for 4.0 m.
- It is quiet around you.
- It is the middle of the day.

WHO YOU CAN SEE
- You do not see anyone nearby.

WHAT YOU HAVE DONE SO FAR
- 2.2 s ago you decided: "Get through the narrow stretch without hassle, keeping my pace and staying to my side of the passage."
  Since then you have moved 0.5 m over to your left.
  You changed those steps at your next decision.
- 1.2 s ago you decided: "Get through the narrow stretch without hassle, keeping my pace and my side of the passage"
  Since then you have moved 0.2 m over to your left.
  You are still carrying out those steps.

Something has changed since you last decided. What do you do now? Your reply replaces whatever is left of your earlier steps. Reply with the JSON object only.
```

Reply (attempt 1):

```
{"intent": "Get through the narrow stretch smoothly, keeping to my side and my pace", "steps": [{"start": "now", "speed_mps": 1.3, "until": {"at_distance_m": 0.3}}, {"start": {"at_distance_m": 0.3}, "speed_mps": 1.3, "until": "i_am_out_of_the_stretch"}], "reason": "Nobody is nearby, so I'll just walk at my usual pace through the narrowing, staying slightly left of centre where I've moved to, and clear it without fuss."}
```
Could not be read: until_at_distance_with_nobody_in_view: steps[0].until

Reply (attempt 2):

```
{"intent": "Get through the narrow stretch smoothly, keeping my pace and my side of the passage", "steps": [{"start": "now", "speed_mps": 1.3, "until": "i_am_out_of_the_stretch"}], "reason": "No one is nearby and the passage is clear, so I will keep walking at my usual pace through the narrowing and stay on my side without any detour."}
```

Coded: {"backed_up": false, "carry_on": false, "n_steps": 1, "side": "none", "slowed": false, "start_after_s": null, "start_distance_m": null, "stopped": false}
What came of it, until 4.9 s (decision_point): plan running, smallest gap to anyone in the encounter 0.306261 m

## Decision point 6: agent 1, its number 3, at 2.2 s

Why: plan_failing

What it was told:

```
ABOUT YOU
- You are 25 years old.
- You are a woman.
- You are on your way to the supermarket.
- You are walking at 1.29 m/s. Your usual walking speed is 1.30 m/s.
- The fastest you can walk is 2.00 m/s.
- Your body is 0.50 m wide.
- You are Indian.
- You are mild-mannered and agreeable.
- You live in Singapore.

WHERE YOU ARE
- You are in a passage 0.80 m wide. The wall on your left is 0.52 m from you, the wall on your right 0.28 m.
- You are inside a stretch of the passage 0.80 m wide and 4.0 m long.
- You have walked 0.1 m into this stretch. Its end ahead of you is 3.9 m away, and the end behind you 0.1 m.
- It is quiet around you.
- It is the middle of the day.

WHO YOU CAN SEE
- You do not see anyone nearby.

WHAT YOU HAVE DONE SO FAR
- 2.2 s ago you decided: "Pass through the narrow stretch safely while giving the man with the cane space to get by."
  Since then you have moved 0.1 m over to your right.
  You are still carrying out those steps.

Something has changed since you last decided. What do you do now? Your reply replaces whatever is left of your earlier steps. Reply with the JSON object only.
```

Reply (attempt 1):

```
{"intent": "Keep walking through the narrow stretch toward the supermarket.", "steps": [{"start": "now", "speed_mps": 1.29, "until": "i_am_out_of_the_stretch"}], "reason": "No one is nearby now, so I can simply continue on my way through the passage."}
```

Coded: {"backed_up": false, "carry_on": false, "n_steps": 1, "side": "none", "slowed": false, "start_after_s": null, "start_distance_m": null, "stopped": false}
What came of it, until 4.9 s (decision_point): plan running, smallest gap to anyone in the encounter 0.306261 m

## Decision point 7: agent 0, its number 4, at 4.9 s

Why: came_into_view:1

What it was told:

```
ABOUT YOU
- You are 25 years old.
- You are a man.
- You are on your way to the supermarket.
- You are standing still. Your usual walking speed is 1.30 m/s.
- The fastest you can walk is 2.00 m/s.
- Your body is 0.50 m wide.
- You are Indian.
- You are walking with a cane.
- You are looking at your phone as you walk.
- You are confident and assertive.
- You live in Singapore.

WHERE YOU ARE
- You are in a passage 1.75 m wide. The wall on your left is 0.33 m from you, the wall on your right 1.42 m.
- 0.2 m ahead of you, the passage narrows to 0.80 m for 4.0 m.
- It is quiet around you.
- It is the middle of the day.

WHO YOU CAN SEE
- Person 1, 0.8 m away, ahead of you and 32° to your right.
  They are walking at 1.29 m/s, in the opposite direction to you, and the distance between you is shrinking.
  Their body is 0.50 m wide.
  They look about 25 years old.
  They look like a woman.
  Since you last looked, they have just come into view.
  They look Indian.
  You do not find them especially attractive.
  You have never seen them before.

WHAT YOU HAVE DONE SO FAR
- 4.9 s ago you decided: "Get through the narrow stretch without hassle, keeping my pace and staying to my side of the passage."
  Since then you have moved 0.5 m over to your left.
  You changed those steps at your next decision.
- 3.9 s ago you decided: "Get through the narrow stretch without hassle, keeping my pace and my side of the passage"
  Since then you have moved 0.2 m over to your left.
  You changed those steps at your next decision.
- 2.7 s ago you decided: "Get through the narrow stretch smoothly, keeping my pace and my side of the passage"
  Since then you have not moved over to either side.
  You are still carrying out those steps.

At your current speeds you would meet Person 1 in about 0.5 s.

Something has changed since you last decided. What do you do now? Your reply replaces whatever is left of your earlier steps. Reply with the JSON object only.
```

Reply (attempt 1):

```
{"intent": "Pass Person 1 in the narrow stretch without colliding, giving them room while keeping to my side.", "steps": [{"start": "now", "speed_mps": 1.30, "sidestep": {"to": "left", "metres": 0.25}, "until": "other_passes"}, {"start": "now", "speed_mps": 1.30, "until": "i_am_out_of_the_stretch"}], "reason": "The gap is very tight and they are already close, so a small step to my left toward the wall opens enough room for both of us, and I keep walking at my usual pace."}
```

Coded: {"backed_up": false, "carry_on": false, "n_steps": 2, "side": "left", "slowed": false, "start_after_s": null, "start_distance_m": null, "stopped": false}
What came of it, until 6.0 s (passed): plan running, smallest gap to anyone in the encounter 0.153692 m

## Decision point 8: agent 1, its number 4, at 4.9 s

Why: came_into_view:0

What it was told:

```
ABOUT YOU
- You are 25 years old.
- You are a woman.
- You are on your way to the supermarket.
- You are walking at 1.29 m/s. Your usual walking speed is 1.30 m/s.
- The fastest you can walk is 2.00 m/s.
- Your body is 0.50 m wide.
- You are Indian.
- You are mild-mannered and agreeable.
- You live in Singapore.

WHERE YOU ARE
- You are in a passage 0.80 m wide. The wall on your left is 0.52 m from you, the wall on your right 0.28 m.
- You are inside a stretch of the passage 0.80 m wide and 4.0 m long.
- You have walked 3.6 m into this stretch. Its end ahead of you is 0.4 m away, and the end behind you 3.6 m.
- It is quiet around you.
- It is the middle of the day.

WHO YOU CAN SEE
- Person 1, 0.8 m away, ahead of you and 32° to your right.
  They are standing still, facing in the opposite direction to you.
  Their body is 0.50 m wide.
  They look about 25 years old.
  They look like a man.
  Since you last looked, they have just come into view.
  They look Indian.
  They are walking with a cane.
  They are looking at their phone as they walk.
  You do not find them especially attractive.
  You have never seen them before.

WHAT YOU HAVE DONE SO FAR
- 4.9 s ago you decided: "Pass through the narrow stretch safely while giving the man with the cane space to get by."
  Since then you have moved 0.1 m over to your right.
  You changed those steps at your next decision.
- 2.7 s ago you decided: "Keep walking through the narrow stretch toward the supermarket."
  Since then you have moved 0.1 m over to your right.
  You are still carrying out those steps.

At your current speeds you would meet Person 1 in about 0.5 s.

Something has changed since you last decided. What do you do now? Your reply replaces whatever is left of your earlier steps. Reply with the JSON object only.
```

Reply (attempt 1):

```
{"intent": "Give the man with the cane room to get past me in this narrow passage without crowding him.", "steps": [{"start": "now", "speed_mps": 0.6, "sidestep": {"to": "left", "metres": 0.15}, "until": {"seconds": 1.0}}, {"start": {"after_seconds": 1.0}, "speed_mps": 0.7, "until": "other_passes"}], "reason": "He's facing me and using a cane, so I'll slow down, shift toward the wall on my left to open space on his cane side, and let him pass before carrying on."}
```

Coded: {"backed_up": false, "carry_on": false, "n_steps": 2, "side": "left", "slowed": true, "start_after_s": null, "start_distance_m": null, "stopped": false}
What came of it, until 6.0 s (passed): plan completed, smallest gap to anyone in the encounter 0.153692 m

## Debrief: agent 0

Reply (attempt 1):

```
{"basis": "Nothing formal, just everyday judgment: they were close, in a narrow stretch, and I moved to open a gap so we could pass without bumping. Singapore doesn't have a side-keeping rule for footpaths, so it was common sense rather than any law or study.", "kind": "common_sense", "source": "none", "applies_to": "Pass Person 1 in the narrow stretch without colliding, giving them room while keeping to my side.", "side_basis": "where_they_were", "side_detail": "They were ahead and to my right, and my left wall was close, so a small step left kept me against my side and opened the gap on their side."}
```

## Debrief: agent 1

Reply (attempt 1):

```
{"basis": "Just common sense: he was using a cane and looking at his phone, and the passage is narrow, so I slowed and shifted to give him room to pass.", "kind": "common_sense", "source": "none", "applies_to": "the most recent decision to give the man with the cane room to get past", "side_basis": "more_room", "side_detail": "The wall on my left was farther from me than the wall on my right, so stepping left opened up more usable space; in Singapore there isn't a fixed keep-left or keep-right rule I was following."}
```

## Totals

12 call(s), 2 retried; tokens {"completion_tokens": 1744, "prompt_cache_hit_tokens": 11392, "prompt_cache_miss_tokens": 4889, "prompt_tokens": 16281, "reasoning_tokens": 0}; USD 0.001813926
