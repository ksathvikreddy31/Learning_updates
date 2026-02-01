import main
import calculator
import formatter
try:
    data = main.get_user_data()
    total = calculator.total_expense(
        data["rent"],
        data["food"],
        data["electricity"],
        data["internet"]
    )
    per_day = calculator.daily_expense(total)
    print("\n--- Student Details ---")
    print(
        formatter.format_user_info(
            name=data["name"],
            phone=data["phno"],
            email=data["email"]
        )
    )
    print("\n--- Expense Report ---")
    print("Total Monthly Expense:", total)
    print("Average Daily Expense:", round(per_day, 2))
except ValueError as e:
    print("Error:", e)
