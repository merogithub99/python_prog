import random
import string


chars =" " +  string.punctuation + string.digits +string.ascii_letters
# print(chars)

chars=list(chars)
key = chars.copy()

random.shuffle(key)

print(f"Chars:  {chars}" )
print(f"key : {key}")


plain_text= input("Enter a message to encrypt: ")

cipher_text=""
for letter in plain_text:
  index = chars.index(letter)
  cipher_text+= key[index]


print(f"original: {plain_text}")
print(f"cipher: {cipher_text}")


cipher_text= input("Enter a message to decrypt: ")

plain_text=""
for letter in cipher_text:
  index = key.index(letter)
  plain_text+= chars[index]


print(f"original: {cipher_text}")
print(f"cipher: {plain_text}")