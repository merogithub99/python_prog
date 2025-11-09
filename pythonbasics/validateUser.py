# username myst not be more than 12 chars
# username must not contain spaces 
# username must not contains digits 


username = input("Enter the username")

if len(username)>12:
  print("exceeds 12 digits")
elif not username.isalpha(): #it checks digits and white spaces too
  print("digits and white space not supported")
# elif not username.find(" ") ==-1:
#   print("Spaces not supported")
#   username.find(" ") == -1

# This checks whether the result is -1, meaning "no space was found".

# not username.find(" ") == -1

# The not negates the condition.

# So if no space → True becomes False

# If there is a space → False becomes True
else:
  print(f"Welcome {username}")