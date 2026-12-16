from models.user import User


class Customer(User):
    role = "customer"
    next_id = 1

    def __init__(self, name, email, customer_id=None):
        super().__init__(name, email)

        if customer_id is None:
            customer_id = Customer.next_id
        self.id = customer_id

        if customer_id >= Customer.next_id:
            Customer.next_id = customer_id + 1

        self.bookings = []

    def add_booking(self, booking):
        self.bookings.append(booking)

    def describe(self):
        return f"Customer #{self.id}: " + super().describe()

    def to_dict(self):
        return {"id": self.id, "name": self.name, "email": self.email}

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["email"], data["id"])