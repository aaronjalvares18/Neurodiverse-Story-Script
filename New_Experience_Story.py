import random

story_template = """
A long time ago, there was a person named {name}. {name} was looking for something new to learn.
The topic of {topic} suddenly came to mind. {name} was impressed by the concepts of {topic} and {action_done} it.
It turned out to be {feeling}. It was a new learning experience.
"""

print("What is your main character's name?")
name = input() # You can use your name here. Or someone else's.

print("What topic did they find to learn?")
topic = input() # Insert a topic of interest. E.g. baking, cooking, GenAI, gardening.

print("What did the person do after liking the topic?")
action_done = input() # use lowercase answers only because the placeholder is inside a sentence. Use past tense here. Example: tried.

print("How did the topic feel to our character after he did it?")
feeling = input() # Insert a feeling that ends with "-ing" here. 
#Examples: exciting, boring, frightening.

final_story = story_template.format(
    name = name,
    topic = topic,
    action_done = action_done,
    feeling = feeling
)

print(final_story)        