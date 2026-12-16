class Destination:
    regions = ["Africa", "Asia", "South America", "Europe"]
    next_id = 1

    def __init__(self, name, region, description, destination_id=None):
        self.name = name
        self.region = region
        self.description = description

        if destination_id is None:
            destination_id = Destination.next_id
        self.id = destination_id

        if destination_id >= Destination.next_id:
            Destination.next_id = destination_id + 1

        self.packages = []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        value = value.strip()
        if value == "":
            raise ValueError("Destination name cannot be empty")
        self._name = value

    @property
    def region(self):
        return self._region

    @region.setter
    def region(self, value):
        value = value.strip().title()
        if value not in Destination.regions:
            raise ValueError("Region must be one of: " + ", ".join(Destination.regions))
        self._region = value

    def add_package(self, package):
        self.packages.append(package)
        package.destination = self

    def describe(self):
        return f"Destination #{self.id}: {self.name} ({self.region})"

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "region": self.region,
            "description": self.description,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["region"], data["description"], data["id"])