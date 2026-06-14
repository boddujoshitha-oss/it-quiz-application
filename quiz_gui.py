import tkinter as tk

root = tk.Tk()
root.title("Quiz App")
root.geometry("500x400")

score = 0
q_index = 0

questions = [
    {
        "q": "What does CPU stand for?",
        "options": [
            "Central Process Unit",
            "Central Processing Unit",
            "Computer Personal Unit"
        ],
        "answer": 1
    },
    {
        "q": "What does HTML stand for?",
        "options": [
            "Hypertext Markup Language",
            "Hyper Text Machine Language",
            "High Text Markup Language"
        ],
        "answer": 0
    },
    {
        "q": "What does OS stand for?",
        "options": [
            "Operating System",
            "Open Software",
            "Order System"
        ],
        "answer": 0
    }
]

question_label = tk.Label(root, text="", font=("Arial", 14), wraplength=400)
question_label.pack(pady=20)

result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.pack(pady=10)

def load_question():
    question_label.config(text=questions[q_index]["q"])
    for i in range(3):
        buttons[i].config(
            text=questions[q_index]["options"][i],
            command=lambda i=i: check_answer(i)
        )
    result_label.config(text="")

def check_answer(selected):
    global score, q_index

    if selected == questions[q_index]["answer"]:
        result_label.config(text="✅ Correct!")
        score += 1
    else:
        result_label.config(text="❌ Wrong!")

    q_index += 1

    if q_index < len(questions):
        root.after(1000, load_question)
    else:
        show_result()

def show_result():
    question_label.config(text="Quiz Completed!")
    result_label.config(
        text=f"Your Score: {score}/{len(questions)}"
    )

    for btn in buttons:
        btn.pack_forget()

buttons = []

for i in range(3):
    btn = tk.Button(root, text="", width=40)
    btn.pack(pady=5)
    buttons.append(btn)

load_question()

root.mainloop()