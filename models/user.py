class User:
    """A person who uses the travel planner."""

    def __init__(self, name, email):
        self.name = name      # goes through the name setter below
        self.email = email    # goes through the email setter below

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        value = value.strip()
        if value == "":
            raise ValueError("Name cannot be empty")
        self._name = value

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        value = value.strip()
        if "@" not in value or "." not in value:
            raise ValueError("Email must contain @ and a dot")
        self._email = value

    def describe(self):
        return f"{self.name} ({self.email})"