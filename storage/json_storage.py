
import json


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