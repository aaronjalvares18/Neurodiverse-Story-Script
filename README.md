Neurodiverse Story Script— A Mad Libs-Style Generator

A short, interactive Python script that builds a personalized short story from
user input, using string templating and formatted placeholders.

## What it does

The script asks the user four questions — a character name, a topic, an
action, and a feeling — then fills those answers into a pre-written story
template using Python's `str.format()`.

## What it demonstrates

- String formatting with named placeholders (`{name}`, `{topic}`, etc.)
- Reusing the same variable in multiple places within a template
- Basic interactive input handling with `input()`

## Run it

```bash
python New_Experience_Story.py
```

You'll be prompted for:
1. A character name
2. A topic they're learning (e.g. baking, GenAI, gardening)
3. What they did after liking the topic (past tense, lowercase — e.g. "tried")
4. How the topic felt afterward (an "-ing" word — e.g. "exciting", "frightening")

## Example

**Input:**
```
Name: Maya
Topic: pottery
Action: tried
Feeling: exciting
```

**Output:**
```
A long time ago, there was a person named Maya. Maya was looking for something new to learn.
The topic of pottery suddenly came to mind. Maya was impressed by the concepts of pottery and tried it.
It turned out to be exciting. It was a new learning experience.
```

## Notes

Input isn't validated — entering an answer that doesn't match the expected
tense or word form (e.g. "excite" instead of "exciting") will still run, but
the story will read a bit awkwardly. A natural next step would be adding
basic checks (e.g. confirming the feeling ends in "-ing") before formatting
the final story.
