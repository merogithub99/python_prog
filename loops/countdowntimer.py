import time



# for x in range(0,10):
#   if x==5:
#     continue
#   print(x)
#   time.sleep(1)

# print("times up!")


my_time = int(input("Enter the tiem in seconds:"))

# to reverse we can use (10,0,-1)


for x in range (my_time ,0,-1):
  seconds= x%60
  minutes =int(x/60)%60
  hours = int(x/3600)
  print(f"{hours:02}:{minutes:02}:{seconds:02}")
  # 02 is padding here
  time.sleep(1)

print("TIMES up!")