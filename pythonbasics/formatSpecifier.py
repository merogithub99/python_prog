# format specifier = {value:flags} format a value based on what flags are inserted

# .(number)f = round to that many decimal places (fixed point)
# :(number)= allocate that many spaces ie padding  
# :03= allocate and zero pad that many spaces
# :< = left justify
# :> = right justify 
# :^ = center align


price1 = 3.14159
price2 = -987.65
price3 = 12.34


# round to only 2 digits after dot 
print(f"Price 1 is {price1:.2f}")
print(f"Price 1 is {price2:.2f}")
print(f"Price 1 is {price3:.2f}")

# padding ie.spaces for the output 
# it will take total 10 spaces for the output
print(f"Price 1 is {price1:10}")
print(f"Price 1 is {price2:10}")
print(f"Price 1 is {price3:10}")

# left justified
print(f"Price 1 is {price1:<10}")
print(f"Price 1 is {price2:<10}")
print(f"Price 1 is {price3:<10}")

# right justified
print(f"Price 1 is {price1:>10}")
print(f"Price 1 is {price2:>10}")
print(f"Price 1 is {price3:>10}")

# centered justified
print(f"Price 1 is {price1:^10}")
print(f"Price 1 is {price2:^10}")
print(f"Price 1 is {price3:^10}")

# postive with + and negative with -
print(f"Price 1 is {price1:+10}")
print(f"Price 1 is {price2:+10}")
print(f"Price 1 is {price3:+10}")

# seperates 1000s with , and sign for positive and neg and round upto two digits 

p1= 11111100.2444
p3= 5456456.2444
p2= -45646.2444
print(f"Price 1 is {p1:+,.2f}")
print(f"Price 1 is {p2:+,.2f}")
print(f"Price 1 is {p3:+,.2f}")






