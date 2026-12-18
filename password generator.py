#Password Generator

import random
import string

length = int(input("Enter password length: "))

letters = string.ascii_letters
digits = string.digits
symbols = string.punctuation

characters = letters+digits+symbols
password = ''
for i in range(length):
    password+=random.choice(characters)

print(f"Generated Password:{password}")
