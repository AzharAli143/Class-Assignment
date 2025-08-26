# This is an Encapsulation program in Python

class Student:
    def __init__(self):
        # Private attributes (encapsulated)
        self.__name = None
        self.__marks = 0

    # Setter method to set values (write access)
    def set_data(self, name, marks):
        self.__name = name
        self.__marks = marks

    # Getter method to retrieve values (read access)
    def get_data(self):
        print("Student Name:", self.__name)
        print("Student Marks:", self.__marks)

# Create an object of the class
student1 = Student()

# Set data using setter method
student1.set_data("Azhar", 85)

# Access data using getter method
student1.get_data()

# Trying to access private variables directly will result in an error
# print(student1.__marks)  # Uncommenting this will raise AttributeError
