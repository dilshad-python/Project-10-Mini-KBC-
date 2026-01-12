import time

questions = [
    {
        "question": "Who is the creator of Python?",
        "options": ["A. Dennis Ritchie", "B. Guido van Rossum", "C. James Gosling", "D. Elon Musk"],
        "answer": "B",
        "prize": 1000
    },
    {
        "question": "What is the file extension of Python files?",
        "options": ["A. .pt", "B. .python", "C. .py", "D. .pyt"],
        "answer": "C",
        "prize": 2000
    },
    {
        "question": "Which symbol is used for a list in Python?",
        "options": ["A. {}", "B. ()", "C. []", "D. <>"],
        "answer": "C",
        "prize": 5000
    },
    {
        "question": "Which function is used to display output in Python?",
        "options": ["A. write()", "B. show()", "C. print()", "D. output()"],
        "answer": "C",
        "prize": 5000
    }
]

prize = 0
time_limit = 20
all_correct = True

print("🎮 WELCOME TO PYTHON QUIZ GAME 🎮")
print(f"⏱️ You have {time_limit} seconds per question\n")

for index, q in enumerate(questions, start=1):
    print(f"\nQ{index}. {q['question']}")
    for opt in q["options"]:
        print(opt)

    start_time = time.time()

    user = input("Your Answer (A/B/C/D): ").strip().upper()

    end_time = time.time()
    time_taken = end_time - start_time

    if time_taken > time_limit:
        print("⏰ Time Over!")
        all_correct = False
        break

    if user not in ["A", "B", "C", "D"]:
        print("⚠️ Invalid option! Game Over.")
        all_correct = False
        break

    if user == q["answer"]:
        prize += q["prize"]
        print("Correct Answer!")
        print(f"💰 Total Prize: ₹{prize}")
    else:
        print("Wrong Answer!")
        all_correct = False
        break

print("\n GAME FINISHED ")

if all_correct:
    print("🏆 Congratulations! You answered questions correctly")
    print(f"💰 FINAL PRIZE: ₹{prize}")
else:
    print(f"💰 You won: ₹{prize}")
