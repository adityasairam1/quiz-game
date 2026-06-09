def get_questions():
    return [
        {"question": "What is the capital of France?", "answer": "Paris"},
        {"question": "What is 5 x 5?", "answer": "25"},
        {"question": "What is the largest planet in our solar system?", "answer": "Jupiter"},
        {"question": "Who wrote the play 'Hamlet'?", "answer": "Shakespeare"},
        {"question": "What gas do plants breathe in?", "answer": "Carbon dioxide"}
    ]

questions = get_questions()
score = 0

for index, q in enumerate(questions, 1):
    print(f"Question {index}/{len(questions)}: {q['question']}")
    user = input("Your answer: ")

    if user.lower() == q["answer"].lower():
        print("Correct!")
        score += 1
    else:
        print("Wrong! Answer was:", q["answer"])
    print()  # blank line for readability

print("\nYour score:", score, "out of", len(questions))

# Final message based on score
if score == len(questions):
    print("Perfect score! Excellent!")
elif score >= 3:
    print("Good job!")
elif score >= 1:
    print("Keep practicing!")
else:
    print("Better luck next time!")
