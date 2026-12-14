
# Online Education System using Hybrid Inheritance
# Base class
class Institute:

    def __init__(self, institute_name):
        self.institute_name = institute_name

    def display_institute(self):
        print("Institute Name:", self.institute_name)

# Course class inherits Institute
class Course(Institute):

    def __init__(self, institute_name, course_name):
        super().__init__(institute_name)
        self.course_name = course_name

    def display_course(self):
        print("Course Name:", self.course_name)

# Student class inherits Institute
class Student(Institute):

    def __init__(self, institute_name, student_name, roll):
        super().__init__(institute_name)
        self.student_name = student_name
        self.roll = roll

    def display_student(self):
        print("Student Name:", self.student_name)
        print("Roll Number:", self.roll)

# Result inherits both Course and Student
class Result(Course, Student):

    def __init__(self, institute, course, name, roll, marks):

        # Initialize Institute directly
        Institute.__init__(self, institute)

        # Initialize course details
        self.course_name = course

        # Initialize student details
        self.student_name = name
        self.roll = roll

        # Store marks
        self.marks = marks

    # Display complete result
    def display_result(self):

        print("\n----- ONLINE EDUCATION SYSTEM -----")

        self.display_institute()
        self.display_course()
        self.display_student()

        print("Marks:", self.marks)

        # Check pass or fail
        if self.marks >= 40:
            print("Result: PASS")
        else:
            print("Result: FAIL")


# Main program

# Accept student details
name = input("Enter student name: ")
roll = int(input("Enter roll number: "))
course = input("Enter course name: ")
marks = float(input("Enter marks: "))

# Create Result object
r = Result(
    "JSPM Technical Campus",
    course,
    name,
    roll,
    marks
)

# Display result
r.display_result()
