from chains import make_flashcards, make_quiz

topic = "Photosynthesis"

print("=== 5 Flashcards ===")
flashcards = make_flashcards(topic)
for i, card in enumerate(flashcards.cards, 1):
    print(f"\n{i}. Q: {card.question}")
    print(f"   A: {card.answer}")

print("\n\n=== Quiz Time ===")
quiz = make_quiz(topic)
score = 0

for i, q in enumerate(quiz.questions, 1):
    print(f"\nQ{i}. {q.question}")
    for j, option in enumerate(q.options):
        print(f"  {j}. {option}")
    ans = int(input("Your answer (0-3): "))
    if ans == q.correct_index:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong. Correct answer: {q.correct_index}. {q.options[q.correct_index]}")

print(f"\nYour Score: {score}/{len(quiz.questions)}")