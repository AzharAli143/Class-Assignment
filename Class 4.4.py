# This is an exception handling program

try:
    # Code that may cause an error
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter another number: "))
    result = num1 / num2
    print("Result:", result)

except ZeroDivisionError:
    # Handles division by zero error
    print("Error: You cannot divide by zero.")

except ValueError:
    # Handles input error if user enters a non-integer
    print("Error: Please enter a valid number.")

except Exception as e:
    # Handles any other unexpected error
    print("An unexpected error occurred:", e)

finally:
    print("Program execution completed.")
