import re


def ask_text(prompt):
    while True:
        value = input(prompt).strip()
        if value != "":
            return value
        print("This cannot be empty. Try again.")


def ask_number(prompt):
    while True:
        value = input(prompt).strip()
        try:
            number = float(value)
        except ValueError:
            print("Please enter a number.")
            continue
        if number <= 0:
            print("The number must be greater than zero.")
            continue
        if number == int(number):
            number = int(number)
        return number


def ask_whole_number(prompt):
    while True:
        value = input(prompt).strip()
        if value.isdigit():
            return int(value)
        print("Please enter a whole number.")


def ask_choice(prompt, options):
    while True:
        value = input(prompt).strip()
        if value in options:
            return value
        print("Invalid choice. Pick one of: " + ", ".join(options))


def ask_email(prompt):
    while True:
        value = input(prompt).strip()
        if re.match(r"^[\w.+-]+@[\w-]+\.[\w.]+$", value):
            return value
        print("Enter a valid email, such as name@mail.com")


def ask_date(prompt):
    while True:
        value = input(prompt).strip()
        if re.match(r"^\d{4}-\d{2}-\d{2}$", value):
            return value
        print("Enter the date like 2026-12-31")


def ask_yes_no(prompt):
    answer = ask_choice(prompt + " (y/n): ", ["y", "n"])
    return answer == "y"