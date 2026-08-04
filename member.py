import utils
from datetime import date

class Member:
    def __init__(self, member_id, name, email, membership_date=None):
        self.member_id = member_id
        self.name = name
        self.email = email
        if membership_date is None:
            membership_date = date.today().isoformat()
        self.membership_date = membership_date
        self.borrowed_books = []

    @classmethod
    def from_user_input(cls):
        member_id = input("Enter Member ID: ")
        if not member_id.isdigit(): raise ValueError("Member ID must be a number")
        member_id = int(member_id)

        name = input("Enter Member Name: ").lower()
        name = utils.validate_non_empty(name, "Member Name")

        email = input("Enter Member Email: ").lower()
        email = utils.validate_email(email)

        return cls(
            member_id=member_id,
            name=name.capitalize(),
            email=email,
        )

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "name": self.name,
            "email": self.email,
            "membership_date": self.membership_date,
            "borrowed_books": self.borrowed_books
        }

    @classmethod
    def from_dict(cls, data):
        member = cls(
            member_id=data["member_id"],
            name=data["name"],
            email=data["email"],
            membership_date=data["membership_date"]
        )
        member.borrowed_books = data["borrowed_books"]

        return member

    def __str__(self):
        return f"Member ID: {self.member_id}, Name: {self.name}, Email: {self.email}, Membership Date: {self.membership_date}, Borrowed Books: {self.borrowed_books}"