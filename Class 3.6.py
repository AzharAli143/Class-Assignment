# This is an inheritance program in Python

# Base class / Parent class
class Course:
    def __init__(self):
        self.name = "Automation Testing"

    def show_course(self):
        print("Course Name:", self.name)

# Derived class / Child class inheriting from Course
class Student(Course):
    def __init__(self):
        # Call the constructor of the parent class
        super().__init__()
        self.student_name = "Azhar"

    def show_student(self):
        print("Student Name:", self.student_name)

# Create an object of the child class
student1 = Student()

# Call methods from both child and parent class
student1.show_student()     # Method from child class
student1.show_course()      # Inherited method from parent class
