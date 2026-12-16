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