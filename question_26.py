# Step 1: Create a custom exception class
class NegativeNumberError(Exception):
    pass   # 'pass' means no extra code, just defining new exception


try:
    # Step 2: Take input from user
    num = int(input("Enter a positive number: "))

    # Step 3: Check condition
    if num < 0:
        # Raise custom exception
        raise NegativeNumberError("Negative numbers are not allowed!")

    # If valid input
    print("You entered:", num)

# Step 4: Handle custom exception
except NegativeNumberError as e:
    print("Custom Exception:", e)

# Handle other possible errors
except ValueError:
    print("Invalid input! Please enter a number.")

# Step 5: Finally block (always executes)
finally:
    print("Program execution completed.")