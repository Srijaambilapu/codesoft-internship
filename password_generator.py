import string
import secrets


def show_title():
    print("\n" + "=" * 50)
    print("          🔐 CODSOFT PASSWORD GENERATOR")
    print("=" * 50)


def get_length():
    while True:
        try:
            length = int(input("Enter password length: "))

            if length < 4:
                print("❌ Password length should be at least 4.")
            elif length > 50:
                print("❌ Password length should not exceed 50.")
            else:
                return length

        except ValueError:
            print("❌ Please enter a valid number.")


def generate_password(length):
    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = "".join(
        secrets.choice(characters)
        for _ in range(length)
    )

    return password


def main():
    while True:
        show_title()

        length = get_length()

        password = generate_password(length)

        print("\n" + "-" * 50)
        print("🔑 Generated Password:")
        print(password)
        print("-" * 50)

        again = input("\nGenerate another password? (y/n): ").strip().lower()

        if again != "y":
            print("\nThank you for using Password Generator! 👋")
            break


if __name__ == "__main__":
    main()