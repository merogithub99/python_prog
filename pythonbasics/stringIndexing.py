# indexing = accessing elements of a sequence using [] (indexing operation)
# [start : end : step]


credit_number = "1234-5678-9012-3456"
print(credit_number[0])
print(credit_number[:4])  
print(credit_number[1:4])
print(credit_number[5:9])
print(credit_number[5:])
print(credit_number[-1])
# it returns the last element of the string ie.6
print(credit_number[::3])


# for only last 4 digits 
last_digits = credit_number[-4:]
print(f"xxxx-xxxx-xxxx-{last_digits}")

print(credit_number[0:4:2])


# reversing the all sequence 
print(credit_number[::-1])





