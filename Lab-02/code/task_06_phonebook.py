# Original exercise logic; sample contact details replaced with fictional placeholders.
phonebook = {
    ("Example", "Student"): "PHONE-001",
    ("Sample", "Contact"): "PHONE-002",
    ("Practice", "User"): "PHONE-003",
}

first = input("First name: ")
last = input("Last name: ")

key = (first, last)

if key in phonebook:
    print("Number:", phonebook[key])
else:
    print("No entry found for", first, last)
