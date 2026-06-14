import random
print("Welcome to the IT Quiz!")
score = 0
questions = [
    {
        "question": "What does CPU stand for?",
        "options": [
            "a. Central Process Unit",
            "b. Central Processing Unit",
            "c. Computer Process Unit"
        ],
        "answer": "b"
    },
    {
        "question": "What does HTML stand for?",
        "options": [
            "a. Hypertext Markup Language",
            "b. Hyper Markup Language",
            "c. Hypertext Message Language"
        ],
        "answer": "a"
    },
    {
        "question": "What does DBMS stand for?",
        "options": [
            "a. Database Monitoring System",
            "b. Database Management System",
            "c. Database Manipulating System"
        ],
        "answer": "b"
    },
    {
        "question": "What does OS stand for?",
        "options": [
            "a. Operational Session",
            "b. Optional System",
            "c. Operating System"
        ],
        "answer": "c"
    },
    {
        "question": "What does SQL stand for?",
        "options": [
            "a. Structured Query Language",
            "b. System Query Language",
            "c. Sequential Query Language"
        ],
        "answer": "a"
    },
    {
        "question": "What does AI stand for?",
        "options": [
            "a. Automated Intelligence",
            "b. Artificial Intelligence",
            "c. Advanced Intelligence"
        ],
        "answer": "b"
    }
]
random.shuffle(questions)
for i, q in enumerate(questions, start=1):
    print(f"\n{i}. {q['question']}")
    for option in q["options"]:
        print(option)
    answer = input("Enter your choice (a/b/c): ")
    if answer.lower() == q["answer"]:
        print("Correct!")
        score += 1
    else:
        print("Wrong!")
        print(f"Correct answer: {q['answer']}")
total_questions = len(questions)
percentage = (score / total_questions) * 100
print("\nQuiz Completed!")
print(f"Score: {score}/{total_questions}")
print(f"Percentage: {percentage:.2f}%")
if percentage >= 75:
    print("Excellent!")
elif percentage >= 50:
    print("Good Job!")
else:
    print("Keep Practicing!")
try:
    with open("highscore.txt", "r") as file:
        highscore = int(file.read())
except:
    highscore = 0
if score > highscore:
    print("New High Score!")
    with open("highscore.txt", "w") as file:
        file.write(str(score))
else:
    print(f"Current High Score: {highscore}")