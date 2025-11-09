# shopping cart program
# ask the user to enter the food and their prizes or q to quit 


foods= []
prices=[]
total=0


while True:
  food = input("Enter the food in cart: (q to quit)").lower()
  if food=="q":
    break
  else:
    price = float(input(f"Enter the price of the {food}: RS "))
    foods.append(food)
    prices.append(price)


print("-------your cart----------")
print(foods)
print(prices)

for price in prices:
  total+= price
print(f"The total price of the food you bought is {total}")

   