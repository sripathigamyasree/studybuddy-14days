from pydantic import BaseModel, Field

class Flashcard(BaseModel):
    question: str = Field(description="Short question on the topic")
    answer: str = Field(description="Short clear answer")

class FlashcardSet(BaseModel):
    topic: str
    cards: list[Flashcard]

class QuizQuestion(BaseModel):
    question: str = Field(description="One MCQ question")
    options: list[str] = Field(description="Exactly 4 options")
    correct_index: int = Field(description="Index of correct option, 0 to 3")

class QuizSet(BaseModel):
    topic: str
    questions: list[QuizQuestion]