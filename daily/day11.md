# Day 11 - RAG: Ask My Notes

## What I built
StudyBuddy v0.2 answers only from data/photosynthesis_ncert.pdf
using RAG: Retrieve chunks, Augment prompt, Generate answer.

## Test results
- What is photosynthesis? Answered with source page 20
- Where does photosynthesis take place? Answered from notes
- What is the role of chlorophyll? Answered from notes
- Raw materials for photosynthesis? Answered from notes
- What is released during photosynthesis? Oxygen
- Who won IPL 2026? I don't know from the notes.
- What is the capital of France? I don't know from the notes.

## Failure I fixed
Import errors due to wrong paths. Fixed by using
from rag import ask_notes, from llm import get_llm,
from kb import build_index.

## Learning
Strict prompt + citations stop hallucination.
