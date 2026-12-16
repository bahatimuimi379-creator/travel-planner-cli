def show_destinations(service):
    if not service.destinations:
        print("No destinations yet.")
        return
    for destination in service.destinations:
        print(destination.describe())


def show_packages(service, destination=None):
    if destination:
        packages = destination.packages
    else:
        packages = service.packages
    if not packages:
        print("No packages yet.")
        return
    for package in packages:
        print(package.describe())


def show_bookings(bookings):
    if not bookings:
        print("No bookings yet.")
        return
    for booking in bookings:
        print(booking.describe())