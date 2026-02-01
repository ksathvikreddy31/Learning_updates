import status
import searchlocation
import os

invoice = []
USER_DB = "users.txt"

def save_user(name, age, email, password):
    with open(USER_DB, "a") as f:
        f.write(f"{email},{password},{name},{age}\n")

def validate_user(email, password):
    if not os.path.exists(USER_DB):
        return None
    with open(USER_DB, "r") as f:
        for line in f:
            if "," not in line: continue
            parts = line.strip().split(",")
            if len(parts) < 4: continue
            stored_email, stored_pass, name, age = parts[0], parts[1], parts[2], parts[3]
            if stored_email == email and stored_pass == password:
                return {"Name": name, "Age": int(age), "Email": email, "Password": password}
    return None

def book_ride(user_details):
    invoice.append(user_details)
    location = input("Enter your location: ")
    invoice.append(f'location:{searchlocation.searchlocations(location)}')
    destination = input("Enter your destination: ")
    invoice.append(f'destination:{searchlocation.searchlocations(destination)}')
    distance = searchlocation.calculate_distance(location, destination)
    invoice.append(f'distance:{distance} km')
    
    driver = searchlocation.drivers()
    invoice.append(f'driver:{driver}')
    
    invoice.append(f'status:{status.check_status(driver)}')
    
    print(invoice)
    
    with open("invoice.txt", "w") as f:
        for item in invoice:
            f.write(f"{item}\n")
    print("Invoice saved to invoice.txt")

def main():
    print("Welcome to Uber Application")
    while True:
        choice = input("1. Register\n2. Login\nEnter choice: ")
        
        if choice == "1":
            print("--- Registration ---")
            name = input("Enter your name: ")
            age = int(input("Enter your age: "))
            email = input("Enter your email: ")
            password = input("Enter your password: ")
            
            save_user(name, age, email, password)
            print("Registration Successful! Proceeding to booking...")
            
            user_details = {
                "Name": name,
                "Age": age,
                "Email": email,
                "Password": password
            }
            book_ride(user_details)
            break
            
        elif choice == "2":
            print("--- Login ---")
            email = input("Enter your email: ")
            password = input("Enter your password: ")
            
            user_details = validate_user(email, password)
            if user_details:
                print("Login Successful!")
                book_ride(user_details)
                break
            else:
                print("Invalid Credentials or User not found. Please register first.")
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()
