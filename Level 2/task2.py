import random
import string

def generate_password(length=12):
    if length < 4:
        raise ValueError("Password length must be at least 4.")

    uppercase = list(string.ascii_uppercase)
    lowercase = list(string.ascii_lowercase)
    digits    = list(string.digits)
    all_chars = uppercase + lowercase + digits

    password = [
        random.choice(uppercase),
        random.choice(lowercase),
        random.choice(digits)
    ]

    for _ in range(length - 3):
        password.append(random.choice(all_chars))

    random.shuffle(password)

    result = ''
    for char in password:
        result += char

    return result

print("Generated Password:", generate_password(12))