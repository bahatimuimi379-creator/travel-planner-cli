
import re


class Booking:
    statuses = ["pending", "confirmed", "cancelled"]
    next_id = 1

    def __init__(self, customer, package, date, status="pending", booking_id=None):
        self.customer = customer
        self.package = package
        self.date = date
        self.status = status

        if booking_id is None:
            booking_id = Booking.next_id
        self.id = booking_id

        if booking_id >= Booking.next_id:
            Booking.next_id = booking_id + 1

        customer.add_booking(self)
        package.add_booking(self)

    @property
    def date(self):
        return self._date

    @date.setter
    def date(self, value):
        value = value.strip()
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", value):
            raise ValueError("Date must look like 2026-12-31")
        self._date = value

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        value = value.strip().lower()
        if value not in Booking.statuses:
            raise ValueError("Status must be one of: " + ", ".join(Booking.statuses))
        self._status = value

    def describe(self):
        return f"Booking #{self.id}: {self.customer.name} booked {self.package.name} on {self.date} [{self.status}]"

    def to_dict(self):
        return {
            "id": self.id,
            "customer_id": self.customer.id,
            "package_id": self.package.id,
            "date": self.date,
            "status": self.status,
        }

    @classmethod
    def from_dict(cls, data, customer, package):
        return cls(customer, package, data["date"], data["status"], data["id"])