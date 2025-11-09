# membership_operator = used to test whether a value or variable is found in a sequence (String,list ,tuple,set or dictionary)
# 1.in
#  2.not in

# word = "APPLE".lower()

# letter=input("Guess a letter in a word: ").lower()

# if letter in word:
#   print(f"{letter} is found in  {word}")
# else:
#   print(f"{letter} is not found in  {word}")

# print("for not in operator")
# if letter not in word:
#     print(f"{letter} is not found in  {word}")
# else:
#      print(f"{letter} is found in  {word}")


# students ={"ram","hari","gita"}

# con=True
# while con:
#   student =input("Enter the name of the student: or q for quit ")

#   if student in students:
#     print(f"{student} is a student")
#   elif student=="q":
#     con=False
#   else:
#     print(f"{student} is not in student list")


# grades = {"ram": "A", "hari": "B"}

# student = input("Enter a name to see a grade of:")

# if student in grades:
#     print(f"The grade of student {student} is {grades[student]}")

# else:
#     print("student not found")

# print(student)


# to check the validity of the email

email = "sushant999@gmailcom"

if "@" in email and "." in email:
    print("valid email")
else:
    print("invalid email")