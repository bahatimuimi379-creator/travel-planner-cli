from models.user import User


class Admin(User):
    role = "admin"

    def __init__(self, name, email, password):
        super().__init__(name, email)
        self.password = password

    @property
    def password(self):
        return self._password

    @password.setter
    def password(self, value):
        if len(value) < 4:
            raise ValueError("Password must have at least 4 characters")
        self._password = value

    def check_password(self, attempt):
        return attempt == self._password

    def describe(self):
        return "Admin: " + super().describe()