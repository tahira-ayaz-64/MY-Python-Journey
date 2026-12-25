
# main.py

from helpers import (
    convert_temperature,
    analyze_text,
    calculate_tip,
    generate_password
)


def display_menu():
    """Display the main menu of the Python Toolkit."""
    print("\n" + "=" * 40)
    print("       PERSONAL PYTHON TOOLKIT")
    print("=" * 40)
    print("1. Temperature Converter")
    print("2. Word Counter")
    print("3. Tip Calculator")
    print("4. Password Generator")
    print("5. Exit")
    print("=" * 40)


def main():
    """Run the Personal Python Toolkit application."""

    while True:
        display_menu()

        choice = input("Enter your choice (1-5): ").strip()

        try:
            if choice == "1":
                value = float(input("Enter temperature: "))
                unit = input("Convert from (C/F): ").strip().upper()

                result = convert_temperature(value, unit)

                if unit == "C":
                    print(f"Result: {result:.2f} Fahrenheit")
                elif unit == "F":
                    print(f"Result: {result:.2f} Celsius")

            elif choice == "2":
                text = input("Enter your text: ")

                words, characters, sentences = analyze_text(text)

                print("\nText Analysis Results")
                print("Words:", words)
                print("Characters:", characters)
                print("Sentences:", sentences)

            elif choice == "3":
                bill = float(input("Enter bill amount: "))
                tip_percent = float(input("Enter tip percentage: "))
                people = int(input("Enter number of people: "))

                tip, total, per_person = calculate_tip(
                    bill, tip_percent, people
                )

                print("\nTip Calculator Results")
                print(f"Tip Amount: {tip:.2f}")
                print(f"Total Bill: {total:.2f}")
                print(f"Per Person: {per_person:.2f}")

            elif choice == "4":
                length = int(input("Enter password length (minimum 8): "))

                password = generate_password(length)

                print("Generated Password:", password)

            elif choice == "5":
                print("Thank you for using Personal Python Toolkit!")
                break

            else:
                print("Invalid choice! Please select 1 to 5.")

        except ValueError as error:
            print("Error:", error)

        except (EOFError, KeyboardInterrupt):
            print("\nProgram closed.")
            break


if __name__ == "__main__":
    main()
