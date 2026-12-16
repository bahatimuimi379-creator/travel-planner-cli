import json

from models.destination import Destination
from models.package import Package
from models.customer import Customer
from models.admin import Admin
from models.booking import Booking


def file_path(name):
    return "data/" + name + ".json"


def write_json(name, items):
    with open(file_path(name), "w") as file:
        json.dump(items, file, indent=2)


def read_json(name):
    try:
        with open(file_path(name), "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        return []


def to_dicts(items):
    result = []
    for item in items:
        result.append(item.to_dict())
    return result


def save_all(destinations, packages, customers, admins, bookings):
    write_json("destinations", to_dicts(destinations))
    write_json("packages", to_dicts(packages))
    write_json("customers", to_dicts(customers))
    write_json("admins", to_dicts(admins))
    write_json("bookings", to_dicts(bookings))


def make_lookup(items):
    lookup = {}
    for item in items:
        lookup[item.id] = item
    return lookup


def load_all():
    destinations = []
    for data in read_json("destinations"):
        destinations.append(Destination.from_dict(data))
    destination_lookup = make_lookup(destinations)

    packages = []
    for data in read_json("packages"):
        package = Package.from_dict(data)
        destination = destination_lookup.get(data["destination_id"])
        if destination:
            destination.add_package(package)
        packages.append(package)
    package_lookup = make_lookup(packages)

    customers = []
    for data in read_json("customers"):
        customers.append(Customer.from_dict(data))
    customer_lookup = make_lookup(customers)

    admins = []
    for data in read_json("admins"):
        admins.append(Admin.from_dict(data))

    bookings = []
    for data in read_json("bookings"):
        customer = customer_lookup.get(data["customer_id"])
        package = package_lookup.get(data["package_id"])
        if customer and package:
            bookings.append(Booking.from_dict(data, customer, package))

    return destinations, packages, customers, admins, bookings