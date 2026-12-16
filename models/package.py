class Package:
    next_id = 1

    def __init__(self, name, price, package_id=None):
        self.name = name
        self.price = price
        self.destination = None

        if package_id is None:
            package_id = Package.next_id
        self.id = package_id

        if package_id >= Package.next_id:
            Package.next_id = package_id + 1

        self.bookings = []

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        value = value.strip()
        if value == "":
            raise ValueError("Package name cannot be empty")
        self._name = value

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, value):
        if value <= 0:
            raise ValueError("Price must be greater than zero")
        self._price = value

    def add_booking(self, booking):
        self.bookings.append(booking)

    def describe(self):
        place = self.destination.name if self.destination else "no destination"
        return f"Package #{self.id}: {self.name} in {place}, ${self.price}"

    def to_dict(self):
        destination_id = None
        if self.destination:
            destination_id = self.destination.id
        return {
            "id": self.id,
            "name": self.name,
            "price": self.price,
            "destination_id": destination_id,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["price"], data["id"])