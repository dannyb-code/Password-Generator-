import random

def get_password_length():
    while True:
        length = int(input("Enter password length between(9-14): "))
        if 9 <= length <= 14:
            return length
        else:
            print("Password length must be between 9 and 14, try again.")

def generate_password(length):
    upper_case = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    lower_case = list("abcdefghijklmnopqrstuvwxyz")
    numbers = list("0123456789")
    symbols = list("!@#$%^&*()_+")

    generated_password = [
        random.choice(upper_case),
        random.choice(lower_case),
        random.choice(numbers),
        random.choice(symbols)
    ]

    all_characters = upper_case + lower_case + numbers + symbols

    while len(generated_password) < length:
        generated_password.append(random.choice(all_characters))

    random.shuffle(generated_password)

    return "".join(generated_password)

length = get_password_length()
password = generate_password(length)

print("Heres a Secure Password:", password)
