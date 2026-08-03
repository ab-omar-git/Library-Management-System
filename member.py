class Member:
    def __init__(self, member_id, name, email, membership_date):
        self.member_id = member_id
        self.name = name
        self.email = email
        self.membership_date = membership_date
        self.borrowed_books = []

    @classmethod
    def from_user_input(cls):
        member_id = int(input("Enter Member ID: "))
        name = input("Enter Member Name: ").lower()
        email = input("Enter Member Email: ").lower()
        membership_date = input("Enter membership date: ")

        return cls(
            member_id=member_id,
            name=name.capitalize(),
            email=email,
            membership_date=membership_date
        )

    def __str__(self):
        return f"Member ID: {self.member_id}, Name: {self.name},Email: {self.email}, Membership Date: {self.membership_date}, Borrowed Books: {self.borrowed_books}"