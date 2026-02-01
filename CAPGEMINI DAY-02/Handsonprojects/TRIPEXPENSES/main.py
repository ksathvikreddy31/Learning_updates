name = input("Enter the name: ")
phno = input("Enter the phone number: ")
email = input("Enter the email id: ")

phno1 = phno[:2] + "XXXXXX" + phno[-2:]
email1 = email[:2] + "XXXXXX" + email[email.index("@"):]

food = int(input("Enter the food expense: "))
travel = int(input("Enter the travel expense: "))
stay = int(input("Enter the stay expense: "))