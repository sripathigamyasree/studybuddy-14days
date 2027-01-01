# Day 12 - n8n Automation

## What I built
Manual Trigger -> HTTP Request (Wikipedia API)
-> Edit Fields (topic, summary)
-> Basic LLM Chain (Groq)
-> Code (split into 3 items)

Output: Photosynthesis explained in 3 bullet points,
each point as a separate item.

## Failures I fixed
- Local n8n failed: Node v26 too new. Used n8n Cloud.


## Learning
n8n nodes pass JSON to each other, same as Python functions.
