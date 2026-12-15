def register_employee(name, email):
    if not name or not email:
        return "Name and email are required"

    return f"Employee {name} registered successfully"


print(register_employee("Nitin", "nitin@gmail.com"))    