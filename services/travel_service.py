from models.destination import Destination
from models.package import Package
from storage.json_storage import load_all, save_all


class TravelService:
    def __init__(self):
        data = load_all()
        self.destinations = data[0]
        self.packages = data[1]
        self.customers = data[2]
        self.admins = data[3]
        self.bookings = data[4]

    def save(self):
        save_all(
            self.destinations,
            self.packages,
            self.customers,
            self.admins,
            self.bookings,
        )

    def add_destination(self, name, region, description):
        destination = Destination(name, region, description)
        self.destinations.append(destination)
        self.save()
        return destination

    def find_destination(self, destination_id):
        for destination in self.destinations:
            if destination.id == destination_id:
                return destination
        return None

    def update_destination(self, destination, name, region, description):
        destination.name = name
        destination.region = region
        destination.description = description
        self.save()

    def delete_destination(self, destination):
        for package in list(destination.packages):
            self.delete_package(package)
        self.destinations.remove(destination)
        self.save()

    def add_package(self, destination, name, price):
        package = Package(name, price)
        destination.add_package(package)
        self.packages.append(package)
        self.save()
        return package

    def find_package(self, package_id):
        for package in self.packages:
            if package.id == package_id:
                return package
        return None

    def update_package_price(self, package, price):
        package.price = price
        self.save()

    def delete_package(self, package):
        for booking in list(package.bookings):
            self.delete_booking(booking)
        if package.destination:
            package.destination.packages.remove(package)
        self.packages.remove(package)
        self.save()

    def delete_booking(self, booking):
        booking.customer.bookings.remove(booking)
        booking.package.bookings.remove(booking)
        self.bookings.remove(booking)
        self.save()