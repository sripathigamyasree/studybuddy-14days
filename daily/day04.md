# Day 4 - Prompt Templates and Chains

## What I learned
- ChatPromptTemplate with {topic} and {level} variables
- LCEL chain using pipe operator: prompt | llm | parser
- StrOutputParser to get clean text output
- Connecting two chains: explanation -> 3 revision points
- .batch() to process multiple topics at once

## What I built
Created chains.py with:
- explain_chain: explains a topic for school/college level
- study_chain: first explains, then converts into 3 revision points

## Batch Test
Tested 3 topics together using .batch():
1. Photosynthesis
2. Inflation
3. Neural Networks

All 3 gave clear 3-point revision notes.

## Key Takeaway
A chain connects steps like a pipeline. Output of one step becomes input of next step. This is the base for building AI Agents.
