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
    },
    {
        "question": "Which loop is available in Python?",
        "options": ["A. repeat", "B. for", "C. iterate", "D. loop"],
        "answer": "B",
        "prize": 2000
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["A. func", "B. function", "C. define", "D. def"],
        "answer": "D",
        "prize": 5000
    },
    {
        "question": "Which block is used to handle exceptions in Python?",
        "options": ["A. if-else", "B. try-except", "C. for-while", "D. error-handle"],
        "answer": "B",
        "prize": 10000
    },
    {
        "question": "Which function is used to find the length of a list or string in Python?",
        "options": ["A. size()", "B. length()", "C. count()", "D. len()"],
        "answer": "D",
        "prize": 40000
    },

    # 🔹 Added Questions 🔹

    {
        "question": "Which data type is used to store text in Python?",
        "options": ["A. int", "B. float", "C. str", "D. bool"],
        "answer": "C",
        "prize": 8000
    },
    {
        "question": "Which keyword is used to take input from the user in Python?",
        "options": ["A. input()", "B. scan()", "C. read()", "D. get()"],
        "answer": "A",
        "prize": 9000
    },
    {
        "question": "Which operator is used for exponentiation in Python?",
        "options": ["A. ^", "B. **", "C. //", "D. %"],
        "answer": "B",
        "prize": 12000
    },
    {
        "question": "Which data type does not allow duplicate values?",
        "options": ["A. List", "B. Tuple", "C. Set", "D. Dictionary"],
        "answer": "C",
        "prize": 15000
    },
    {
        "question": "Which keyword is used to create a class in Python?",
        "options": ["A. class", "B. object", "C. struct", "D. define"],
        "answer": "A",
        "prize": 20000
    },
    {
        "question": "Which statement is used to stop a loop in Python?",
        "options": ["A. stop", "B. end", "C. break", "D. exit"],
        "answer": "C",
        "prize": 25000
    },
    {
        "question": "Which Python collection stores data as key-value pairs?",
        "options": ["A. List", "B. Tuple", "C. Set", "D. Dictionary"],
        "answer": "D",
        "prize": 30000
    },
    {
        "question": "Which keyword is used to check a condition in Python?",
        "options": ["A. if", "B. check", "C. when", "D. condition"],
        "answer": "A",
        "prize": 35000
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
