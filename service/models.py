"""Account model"""
from service import db


class Account(db.Model):
    """An account"""
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), nullable=False)
    email = db.Column(db.String(64), nullable=False)
    address = db.Column(db.String(256))
    phone_number = db.Column(db.String(32))
    date_joined = db.Column(db.String(32))

    def serialize(self):
        """Account to dict"""
        return {c.name: getattr(self, c.name) for c in self.__table__.columns}

    def deserialize(self, data):
        """Dict to Account"""
        try:
            self.name = data["name"]
            self.email = data["email"]
        except KeyError as error:
            raise ValueError(f"Missing field: {error.args[0]}") from error
        self.address = data.get("address")
        self.phone_number = data.get("phone_number")
        self.date_joined = data.get("date_joined")
        return self
