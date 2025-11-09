questions = (
    "How many elements are there in the periodic table?: ",
    "Which animal lays the largest eggs?: ",
    "Which is the most abundant gas in the Earth's atmosphere?: ",
    "How many bones are in the human body?: ",
    "Which is the hottest planet in the solar system?: ",
)

options = (
    ("A. 118", "B. 120", "C. 116", "D. 119"),
    ("A. Ostrich", "B. Crocodile", "C. Whale", "D. Turtle"),
    ("A. Oxygen", "B. Nitrogen", "C. Carbon Dioxide", "D. Hydrogen"),
    ("A. 200", "B. 206", "C. 208", "D. 201"),
    ("A. Mercury", "B. Venus", "C. Mars", "D. Jupiter"),
)

answers = ("A", "A", "B", "B", "B")  # Correct answers
guesses = []  # will be filled when user plays
score = 0
question_num = 0


for question in questions:
    print("-------------------")
    print(question)
    for option in options[question_num]:
        print(option)
    guess = input("Your answer (Enter A,B,C,D)").capitalize()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("Correct")
    else:
        print("incorrect")
        print(f"{answers[question_num]} is the correct answer")
    question_num += 1


print("-------------------")
print("      results       ")
print("-------------------")
print("ansers: ", end="")
for answer in answers:
    print(answer, end=" ")
print()
for guess in guesses:
    print(guess, end=" ")
print()

score = int(score / len(questions) * 100)

print(f"Your score is : {score} %")
