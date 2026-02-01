print(" Welcome to Zomato Order Calculator")

try:
    price = float(input("Enter price of one item (₹): "))
    quantity = int(input("Enter quantity: "))
    if quantity <= 0:
        raise ValueError("Quantity must be greater than zero")
    total = price * quantity
    avg_price = total / quantity

except ValueError as ve:
    print("Invalid input:", ve)

except ZeroDivisionError:
    print("Quantity cannot be zero (Division Error)")

except Exception as e:
    print("Unexpected error occurred:", e)

else:
    print("\n Order Successful!")
    print(f" Total Bill Amount: ₹{total}")
    print(f" Average price per item: ₹{avg_price}")

finally:
    print("\n Thank you for ordering with Zomato!")
