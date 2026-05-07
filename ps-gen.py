import random

print("Welcome to the Password Generator!")
length = int(input("Enter the desired password length: "))
uppercase = input("Include uppercase letters? (y/n): ").lower() == 'y'
lowercase = input("Include lowercase letters? (y/n): ").lower() == 'y'
digits = input("Include digits? (y/n): ").lower() == 'y'
symbols = input("Include symbols? (y/n): ").lower() == 'y'

characters = ""
if uppercase:
    characters += "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
if lowercase:
    characters += "abcdefghijklmnopqrstuvwxyz"
if digits:
    characters += "0123456789"
if symbols:
    characters += "!@#$%^&*()-+"

if not characters:
    print("No character types selected. Please select at least one type.")
else:
    password = "".join(random.choice(characters) for _ in range(length))
    print(f"Generated password: {password}")