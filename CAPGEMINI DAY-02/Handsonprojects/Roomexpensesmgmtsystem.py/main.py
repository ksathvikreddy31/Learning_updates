def get_user_data():
    name = input("Enter student name: ")
    if not name.isalpha():
        raise ValueError("Name should contain only alphabets")

    phno = input("Enter phone number: ")
    if not phno.isdigit() or len(phno) != 10:
        raise ValueError("Phone number must be 10 digits")

    email = input("Enter email id: ")
    if "@" not in email or "." not in email:
        raise ValueError("Invalid email format")

    masked_phno = phno[:2] + "XXXXXX" + phno[-2:]
    masked_email = email[:2] + "XXXXXX" + email[email.index("@"):]

    rent = int(input("Enter Room Rent: "))
    food = int(input("Enter food expense: "))
    electricity = int(input("Enter electricity bill: "))
    internet = int(input("Enter internet expense: "))

    return {
        "name": name,
        "phno": masked_phno,
        "email": masked_email,
        "rent": rent,
        "food": food,
        "electricity": electricity,
        "internet": internet
    }
