from cli.helpers import ask_text, ask_email, ask_choice
from cli.customer_menu import customer_menu
from cli.admin_menu import admin_menu


def register(service):
    name = ask_text("Your name: ")
    email = ask_email("Your email: ")
    try:
        customer = service.add_customer(name, email)
        print("Account created. Welcome, " + customer.name + "!")
        customer_menu(customer, service)
    except ValueError as error:
        print("Could not register: " + str(error))


def customer_login(service):
    email = ask_email("Your email: ")
    customer = service.find_customer(email)
    if customer is None:
        print("No account with that email. Please register first.")
        return
    customer_menu(customer, service)


def admin_login(service):
    email = ask_email("Admin email: ")
    admin = service.find_admin(email)
    if admin is None:
        print("No admin with that email.")
        return
    attempts = 3
    while attempts > 0:
        password = ask_text("Password: ")
        if admin.check_password(password):
            print("Welcome, " + admin.name + "!")
            admin_menu(service)
            return
        attempts -= 1
        print("Wrong password. Attempts left: " + str(attempts))
    print("Too many wrong attempts.")


def main_menu(service):
    actions = {
        "1": customer_login,
        "2": register,
        "3": admin_login,
    }
    print("=== Travel Planner ===")
    while True:
        print("\n--- Main Menu ---")
        print("1. Customer login")
        print("2. Register as a customer")
        print("3. Admin login")
        print("0. Exit")
        choice = ask_choice("Choose: ", list(actions.keys()) + ["0"])
        if choice == "0":
            print("Goodbye!")
            break
        actions[choice](service)