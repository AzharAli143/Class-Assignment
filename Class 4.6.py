# This is an abstraction program in Python

from abc import ABC, abstractmethod  # Import abstract base class tools


# Abstract class
class Course(ABC):

    # Abstract method - no body, must be implemented in subclass
    @abstractmethod
    def course_details(self):
        pass


# Concrete class that implements the abstract method
class AutomationTesting(Course):

    def course_details(self):
        print("Automation Testing course!")


# Create object of the child class
course = AutomationTesting()

# Call the implemented method
course.course_details()
