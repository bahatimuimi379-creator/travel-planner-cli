from models.destination import Destination
from models.package import Package
from models.customer import Customer
from models.admin import Admin
from models.booking import Booking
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

    def email_taken(self, email):
        email = email.strip().lower()
        for person in self.customers + self.admins:
            if person.email.lower() == email:
                return True
        return False

    def add_customer(self, name, email):
        if self.email_taken(email):
            raise ValueError("A customer with that email already exists")
        customer = Customer(name, email)
        self.customers.append(customer)
        self.save()
        return customer

    def find_customer(self, email):
        email = email.strip().lower()
        for customer in self.customers:
            if customer.email.lower() == email:
                return customer
        return None

    def add_admin(self, name, email, password):
        if self.email_taken(email):
            raise ValueError("A user with that email already exists")
        admin = Admin(name, email, password)
        self.admins.append(admin)
        self.save()
        return admin

    def find_admin(self, email):
        email = email.strip().lower()
        for admin in self.admins:
            if admin.email.lower() == email:
                return admin
        return None

    def add_booking(self, customer, package, date):
        booking = Booking(customer, package, date)
        self.bookings.append(booking)
        self.save()
        return booking

    def find_booking(self, booking_id):
        for booking in self.bookings:
            if booking.id == booking_id:
                return booking
        return None

    def bookings_for_customer(self, customer):
        return list(customer.bookings)

    def update_booking_status(self, booking, status):
        booking.status = status
        self.save()

    def delete_booking(self, booking):
        booking.customer.bookings.remove(booking)
        booking.package.bookings.remove(booking)
        self.bookings.remove(booking)
        self.save()