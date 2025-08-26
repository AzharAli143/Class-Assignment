# This is an abstraction program in Python

from abc import ABC, abstractmethod  # Importing abstract base class tools

# Abstract class
class Course(ABC):

    # Abstract method (nob ody)
    @abstractmethod
    def course_details(self):
        pass

# Child class implementing the abstract method
class AutomationTesting(Course):

    def course_details(self):
        print("This is an automation testing course that covers selenium, Python, and frameworks.")

# Create object of the child class
course = AutomationTesting()

# Call the implented method
course.course_details()
