class Book:
    def __init__(self, isbn, title, author, publication_date):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.publication_date = publication_date
        self.is_borrowed = False
        self.borrowed_by = None

    @classmethod
    def from_user_input(cls):
        isbn = input("Enter the isbn: ")
        title = input("Enter the title: ").lower()
        author = input("Enter the author: ").lower()
        publication_date = input("Enter the publication date: ").lower()

        return cls(
            isbn=isbn,
            title=title.title(),
            author=author.title(),
            publication_date=publication_date
        )

    def __str__(self):
        return f"ISBN: {self.isbn}, Title: {self.title}, Author: {self.author}, Publication Date: {self.publication_date}, Borrowed: {self.is_borrowed}, Borrowed by: {self.borrowed_by}"