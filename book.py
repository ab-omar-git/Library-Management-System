import utils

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
        isbn = utils.validate_isbn(isbn)

        title = input("Enter the title: ").lower()
        title = utils.validate_non_empty(title, "Title")

        author = input("Enter the author: ").lower()
        author = utils.validate_non_empty(author, "Author")
        
        publication_date = input("Enter the publication date: ").lower()

        return cls(
            isbn=isbn,
            title=title.title(),
            author=author.title(),
            publication_date=publication_date
        )

    def to_dict(self):
        return {
            "isbn": self.isbn,
            "title": self.title,
            "author": self.author,
            "publication_date": self.publication_date,
            "is_borrowed": self.is_borrowed,
            "borrowed_by": self.borrowed_by
        }

    @classmethod
    def from_dict(cls, data):
        book = cls(
            isbn=data["isbn"],
            title=data["title"],
            author=data["author"],
            publication_date=data["publication_date"]
        )
        book.is_borrowed = data["is_borrowed"]
        book.borrowed_by = data["borrowed_by"]

        return book

    def __str__(self):
        return f"ISBN: {self.isbn}, Title: {self.title}, Author: {self.author}, Publication Date: {self.publication_date}, Borrowed: {self.is_borrowed}, Borrowed by: {self.borrowed_by}"