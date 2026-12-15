import re

def register_employee(name, email):
    if not name or not email:
        return "Name and email are required"

    email_pattern = r"^[\w.+-]+@[\w-]+\.[\w.-]+$"

    if not re.match(email_pattern, email):
        return "Invalid email address"

    return f"Employee {name} registered successfully"


print(register_employee("Nitin", "nitin@gmail.com"))