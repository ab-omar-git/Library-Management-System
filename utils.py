import re

def validate_non_empty(value, field_name):
    if not value.strip():
        raise ValueError(f"Field {field_name} is required and cannot be empty.")
    return value

def validate_isbn(isbn):
    cleaned = isbn.replace("-", "").replace(" ", "")

    if len(cleaned) != 13 or not cleaned.isdigit():
        raise ValueError("ISBN must be exactly 13 digits (hyphens allowed).")
    return cleaned

def validate_email(email):
    pattern = r'^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$'

    if not re.match(pattern, email):
        raise ValueError(f"Email {email} is not a valid email address. Must be a valid email address.")
    return email