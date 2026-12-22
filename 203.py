# Online Quiz Application using python programming language 

questions = {
    "What is the capital of India?": "Delhi",
    "Which language is used for AI?": "Python",
    "How many days are in a week?": "7",
    "Which symbol is used for comments in Python?": "#",
    "What does CPU stand for?": "Central Processing Unit"
}

score = 0

print("===== ONLINE QUIZ =====")

for question, answer in questions.items():
    print("\n" + question)

    user_answer = input("Your answer: ")

    if user_answer.lower() == answer.lower():
        print("Correct answer!")
        score += 1
    else:
        print("Wrong answer!")
        print("Correct answer:", answer)

print("\n===== QUIZ RESULT =====")
print("Total Questions:", len(questions))
print("Correct Answers:", score)
print("Wrong Answers:", len(questions) - score)
print("Your Score:", score, "/", len(questions))

if score >= 4:
    print("Excellent performance!")
elif score >= 2:
    print("Good try! Keep practicing.")
else:
    print("Keep learning and try again!")
  
