import json

from models.destination import Destination
from models.package import Package
from models.customer import Customer
from models.admin import Admin
from models.booking import Booking

DB_FILE = "data/db.json"


def read_db():
    try:
        with open(DB_FILE, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return {}
    except json.JSONDecodeError:
        return {}


def write_db(data):
    with open(DB_FILE, "w") as file:
        json.dump(data, file, indent=2)


def to_dicts(items):
    result = []
    for item in items:
        result.append(item.to_dict())
    return result


def save_all(destinations, packages, customers, admins, bookings):
    write_db({
        "destinations": to_dicts(destinations),
        "packages": to_dicts(packages),
        "customers": to_dicts(customers),
        "admins": to_dicts(admins),
        "bookings": to_dicts(bookings),
    })


def make_lookup(items):
    lookup = {}
    for item in items:
        lookup[item.id] = item
    return lookup


def load_all():
    db = read_db()

    destinations = []
    for data in db.get("destinations", []):
        destinations.append(Destination.from_dict(data))
    destination_lookup = make_lookup(destinations)

    packages = []
    for data in db.get("packages", []):
        package = Package.from_dict(data)
        destination = destination_lookup.get(data["destination_id"])
        if destination:
            destination.add_package(package)
        packages.append(package)
    package_lookup = make_lookup(packages)

    customers = []
    for data in db.get("customers", []):
        customers.append(Customer.from_dict(data))
    customer_lookup = make_lookup(customers)

    admins = []
    for data in db.get("admins", []):
        admins.append(Admin.from_dict(data))

    bookings = []
    for data in db.get("bookings", []):
        customer = customer_lookup.get(data["customer_id"])
        package = package_lookup.get(data["package_id"])
        if customer and package:
            bookings.append(Booking.from_dict(data, customer, package))

    return destinations, packages, customers, admins, bookings