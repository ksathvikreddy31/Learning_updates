def check_status(driver_name):
    if driver_name != "No drivers available":
        print("Your ride is confirmed")
        print("Thank you for using Uber")
        return "Confirmed"
    else:
        print("Your ride is not confirmed")
        print("Thank you for using Uber")
        return "Not Confirmed"