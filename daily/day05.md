# Day 5 - Structured Output: Flashcards + Quiz

## What I learned
- Pydantic BaseModel to define exact output format
- llm.with_structured_output() to get data, not just text
- Field(description=...) guides the model
- Validation with assert for options and correct_index

## What I built
- schemas.py: Flashcard, FlashcardSet, QuizQuestion, QuizSet
- make_flashcards(topic): returns 5 flashcards
- make_quiz(topic): returns 3 MCQs, each with 4 options
- run_day5.py: playable quiz with score

## Test Result
Topic: Photosynthesis
- 5 flashcards generated successfully
- Quiz score: 2/3

## Flaw I found
Questions were correct but too difficult for normal revision, and model did not give explanation for wrong answers. Next I will add level and explanation field.

## Key Takeaway
Structured output turns LLM text into usable app data. My code can loop, check answers, and calculate score.

## Run
python run_day5.py
