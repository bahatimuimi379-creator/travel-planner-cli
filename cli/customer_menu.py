from cli.helpers import ask_whole_number, ask_choice, ask_date, ask_yes_no
from cli.display import show_destinations, show_packages, show_bookings


def view_destinations(customer, service):
    show_destinations(service)


def view_packages(customer, service):
    if not service.destinations:
        print("No destinations yet.")
        return
    show_destinations(service)
    destination = service.find_destination(ask_whole_number("Destination number (0 for all): "))
    if destination is None:
        show_packages(service)
    else:
        show_packages(service, destination)


def book_package(customer, service):
    if not service.packages:
        print("No packages available yet.")
        return
    show_packages(service)
    package = service.find_package(ask_whole_number("Package number to book: "))
    if package is None:
        print("No package with that number.")
        return
    date = ask_date("Travel date (YYYY-MM-DD): ")
    try:
        booking = service.add_booking(customer, package, date)
        print("Booked: " + booking.describe())
    except ValueError as error:
        print("Could not book: " + str(error))


def view_my_bookings(customer, service):
    show_bookings(service.bookings_for_customer(customer))


def cancel_booking(customer, service):
    bookings = service.bookings_for_customer(customer)
    if not bookings:
        print("You have no bookings.")
        return
    show_bookings(bookings)
    booking = service.find_booking(ask_whole_number("Booking number to cancel: "))
    if booking is None or booking not in bookings:
        print("That is not one of your bookings.")
        return
    if ask_yes_no("Cancel this booking?"):
        service.update_booking_status(booking, "cancelled")
        print("Cancelled: " + booking.describe())


def customer_menu(customer, service):
    actions = {
        "1": view_destinations,
        "2": view_packages,
        "3": book_package,
        "4": view_my_bookings,
        "5": cancel_booking,
    }
    print("\nWelcome, " + customer.name + "!")
    while True:
        print("\n--- Customer Menu ---")
        print("1. View destinations")
        print("2. View packages")
        print("3. Book a package")
        print("4. View my bookings")
        print("5. Cancel a booking")
        print("0. Log out")
        choice = ask_choice("Choose: ", list(actions.keys()) + ["0"])
        if choice == "0":
            break
        actions[choice](customer, service)