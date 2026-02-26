import re

def check_password(password):
    strength = 0

    # Check length
    if len(password) >= 8:
        strength += 1

    # Check lowercase
    if re.search("[a-z]", password):
        strength += 1

    # Check uppercase
    if re.search("[A-Z]", password):
        strength += 1

    # Check numbers
    if re.search("[0-9]", password):
        strength += 1

    # Check special characters
    if re.search("[@#$%^&*!]", password):
        strength += 1

    if strength == 5:
        return "Very Strong"
    elif strength >= 3:
        return "Strong"
    elif strength >= 2:
        return "Medium"
    else:
        return "Weak"


password = input("Enter password: ")
result = check_password(password)

print("Password Strength:", result)
