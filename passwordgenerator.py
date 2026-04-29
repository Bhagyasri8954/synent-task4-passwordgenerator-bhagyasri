import random
import string

def generate_password(length):
    if length < 4:
        print("Password length should be at least 4!")
        return None

    # Character sets
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    special = string.punctuation

    # Ensure at least one character from each category
    password = [
        random.choice(lower),
        random.choice(upper),
        random.choice(digits),
        random.choice(special)
    ]

    # Fill the remaining length
    all_chars = lower + upper + digits + special
    password += random.choices(all_chars, k=length - 4)

    # Shuffle to avoid predictable pattern
    random.shuffle(password)

    # Convert list to string
    return "".join(password)


def main():
    print("===== Password Generator =====")
    try:
        length = int(input("Enter password length: "))
        password = generate_password(length)

        if password:
            print("\nGenerated Strong Password:")
            print(password)

    except ValueError:
        print("Please enter a valid number!")


if __name__ == "__main__":
    main()