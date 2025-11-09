principle= 0
time=0
rate = 0

while True:
  principle = int(input("Enter the principal amount:"))
  if principle<=0:
    print("Principle cannot be zero or neg")
  else:
    break


while True:
  time = int(input("Enter the time :"))
  if time<=0:
    print("Time cannot be zero or neg")
  else:
    break


while True:
  rate = int(input("Enter the rate of interest:"))
  if rate<0:
    print("Principle cannot be negative ")
  else:
    break

total =principle* pow((1+rate/100),time)

print(f"The total balance after {time} years is {total:,}")