import random
import string

def generate_password(length):

    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password


print("===== Password Generator =====")

try:
    length = int(input("Enter password length: "))

    if length < 6:
        print("Password should be at least 6 characters.")
    else:
        pwd = generate_password(length)
        print("\nGenerated Password:", pwd)

except:
    print("Please enter a valid number.")
