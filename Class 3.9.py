# This is an Encapsulation program in Python

class Employee:
    def __init__(self):
        # Private variables (encapsulated)
        self.__name = None
        self.__salary = 0

    # Setter method to set values (write access)
    def set_details(self, name, salary):
        self.__name = name
        self.__salary = salary

    # Getter method to get values (read access)
    def get_details(self):
        print("Employee Name:", self.__name)
        print("Employee Salary:", self.__salary)

# Create object of the class
emp = Employee()

# Set values using setter method
emp.set_details("Azhar", 32000)

# Get values using getter method
emp.get_details()

# Trying to access private variable directly (will cause error if uncommented)
# print(emp.__salary)  #
