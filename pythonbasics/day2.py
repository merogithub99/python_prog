# age = int(input("Enter your age: "))

# if age >80:
#   print("You are too old ")
# elif age>=18:
#   print("You can vote ")
# elif age<1:
#   print("Please get into this earth first child 🤣😂")
# else:
#   print("You cannot vote")



# is_For_Sale=input("Do you want this item on sale: type either True or False:: ").strip().lower()

# if is_For_Sale=="true":
#   is_For_Sale=True
# elif is_For_Sale=="false":
#   is_For_Sale=False
# else:
#   print("Invalid input ......try again")



# print(is_For_Sale)

# if is_For_Sale:
#   print("This item is for sale ")
# else:
#   print("This item is not for sale")


# calculator excercise

# operator = input("Please enter the opertor type(+  -* / )")

# operand1 = int(input("please enter a number 1"))
# operand2 = int(input("please enter a number 2"))

# if operator=="+":
#   result=operand1 + operand2
# elif operator=="-":
#     result=operand1 - operand2
# elif operator=="*":
#     result=operand1 * operand2
# elif operator=="/":
#     result=operand1 / operand2
# else:
#     print("nothing ......invalid inputs ")


# print(f"the result of doing {operator} is {result}")



# weight converter

# weight =float( input("Enter your weight:"))
# unit = input("What is the unit K or L : ").lower()


# if unit=="k":
#   weight=weight*2.205
#   unit="Lbs"
# elif unit=="l":
#   weight=weight/2.205
#   unit="Kgs"
# else:
#   print("Not valid inputs or units may be ")
#   weight=0

# print(f"your weight is {weight} {unit}")

# 90° alt 0176 for degree 
# temperature conversion program 

unit = input("Is this temperature in celsius or fahrenheit (C/F)")
temp = float(input("Enter your temp: "))

if unit=="C":
  temp =(9*temp)/5 +32
  print(temp)
if unit =="F":
  temp=(temp-32)*5/9
  print(temp)
else:
  print("Please valid units and inputs")


