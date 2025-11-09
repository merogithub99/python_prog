menu = {
    "dal_bhat": 200.00,
    "masu_bhat": 300.00,
    "momo": 300.00,
    "pizza": 800.00,
    "burger": 500.00,
    "noodles": 300.00,
    "popcorn": 100.00,
}


cart = []
total = 0


print("-------------Menu------------------")
for key, value in menu.items():
    print(f"{key:10}:Rs{value}")

while True:
    food = input("Enter your food item (q to quit)").lower()
    if food == "q":
        break
    elif menu.get(food) is not None:
        cart.append(food)
        total += menu.get(food)
        print(food, end=" ")

print("-------------Your food-------------")
for food in cart:
    print(food, end=" ")
print()
print(f"Your total is Rs:{total}")
