# This is a polymorphism program in Python

# Define a class for Manual Testing
class ManualTesting:
    def course_info(self):
        print("This is a Manual Testing course.")

# Define another class for Automation Testing
class AutomationTesting:
    def course_info(self):
        print("This is an Automation Testing course.")

# Polymorphism in action using a comon interface
def show_course_details(course):
    course.course_info()

# Create objects of both classes
manual = ManualTesting()
automation = AutomationTesting()

# Call the same function with differnt objects
show_course_details(manual)       # Will call ManualTesting method
show_course_details(automation)   # Will call AutomationTesting method
