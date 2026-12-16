from cli.helpers import ask_text, ask_number, ask_whole_number, ask_choice, ask_yes_no
from cli.display import show_destinations, show_packages, show_bookings
from models.destination import Destination
from models.booking import Booking


def pick_destination(service):
    if not service.destinations:
        print("No destinations yet.")
        return None
    show_destinations(service)
    destination = service.find_destination(ask_whole_number("Destination number: "))
    if destination is None:
        print("No destination with that number.")
    return destination


def pick_package(service):
    if not service.packages:
        print("No packages yet.")
        return None
    show_packages(service)
    package = service.find_package(ask_whole_number("Package number: "))
    if package is None:
        print("No package with that number.")
    return package


def add_destination(service):
    name = ask_text("Destination name: ")
    print("Regions: " + ", ".join(Destination.regions))
    region = ask_text("Region: ")
    description = ask_text("Description: ")
    try:
        destination = service.add_destination(name, region, description)
        print("Added: " + destination.describe())
    except ValueError as error:
        print("Could not add: " + str(error))


def update_destination(service):
    destination = pick_destination(service)
    if destination is None:
        return
    name = ask_text("New name: ")
    print("Regions: " + ", ".join(Destination.regions))
    region = ask_text("New region: ")
    description = ask_text("New description: ")
    try:
        service.update_destination(destination, name, region, description)
        print("Updated: " + destination.describe())
    except ValueError as error:
        print("Could not update: " + str(error))


def delete_destination(service):
    destination = pick_destination(service)
    if destination is None:
        return
    if ask_yes_no("Delete " + destination.name + " and its packages?"):
        service.delete_destination(destination)
        print("Deleted.")


def add_package(service):
    destination = pick_destination(service)
    if destination is None:
        return
    name = ask_text("Package name: ")
    price = ask_number("Price: ")
    try:
        package = service.add_package(destination, name, price)
        print("Added: " + package.describe())
    except ValueError as error:
        print("Could not add: " + str(error))


def update_price(service):
    package = pick_package(service)
    if package is None:
        return
    price = ask_number("New price: ")
    try:
        service.update_package_price(package, price)
        print("Updated: " + package.describe())
    except ValueError as error:
        print("Could not update: " + str(error))


def delete_package(service):
    package = pick_package(service)
    if package is None:
        return
    if ask_yes_no("Delete " + package.name + " and its bookings?"):
        service.delete_package(package)
        print("Deleted.")


def view_bookings(service):
    show_bookings(service.bookings)


def update_booking_status(service):
    if not service.bookings:
        print("No bookings yet.")
        return
    show_bookings(service.bookings)
    booking = service.find_booking(ask_whole_number("Booking number: "))
    if booking is None:
        print("No booking with that number.")
        return
    status = ask_choice("Status (" + ", ".join(Booking.statuses) + "): ", Booking.statuses)
    service.update_booking_status(booking, status)
    print("Updated: " + booking.describe())


def admin_menu(service):
    actions = {
        "1": add_destination,
        "2": update_destination,
        "3": delete_destination,
        "4": add_package,
        "5": update_price,
        "6": delete_package,
        "7": view_bookings,
        "8": update_booking_status,
    }
    while True:
        print("\n--- Admin Menu ---")
        print("1. Add destination")
        print("2. Update destination")
        print("3. Delete destination")
        print("4. Add package")
        print("5. Change package price")
        print("6. Delete package")
        print("7. View all bookings")
        print("8. Update booking status")
        print("0. Log out")
        choice = ask_choice("Choose: ", list(actions.keys()) + ["0"])
        if choice == "0":
            break
        actions[choice](service)