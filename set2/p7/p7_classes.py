# Name: ERICKA JOY C. PALMA
# Section: IV-BSIT-B
# Activity: P7: Student Management System with Classes 
# Date: December 2026

# Subject class
class Subject:

    # initializes all the Subject class information/attributes
    def __init__(self, subject_code, subject_name):
        self.subject_code = subject_code
        self.subject_name = subject_name

    # displays the subject information
    def display_subject(self):
        print("Subject: ", self.subject_code, "-", self.subject_name)

# Student Class
class Student:

    # initializes all the Student class information/attributes
    def __init__(self, student_id, name, course_section, subject, grade):
        self.student_id = student_id
        self.name = name
        self.course_section = course_section
        self.subject = subject
        self.__grade = grade
        #these lines store the information inside the Student object.

    # displays student information
    def display_info(self):
        print("\nStudent ID: ", self.student_id)
        print("Name: ", self.name)
        print("Course & Section: ", self.course_section)
        self.subject.display_subject()
        print("Grade: ", self.get_grade())

    # updates the student's name and course/section
    def update_info(self, new_name, new_course_section):
        self.name = new_name
        self.course_section = new_course_section

    # reads/retrieve the private grade
    def get_grade(self):
        return self.__grade #Student's private grade

    # changes the private grade after validation
    def update_grade(self, new_grade):

        if 0 <= new_grade <= 100:
            self.__grade = new_grade
            print("Grade updated successfully!")
        else:
            print("Invalid grade! Grade must be between 0 and 100.")

# Section class
class Section:

    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    # adds a Student object to the section
    def add_student(self, student):
        self.students.append(student)

    # displays all students in the section
    def display_student(self):
        print("\n================================")
        print("   SECTION:", self.section_name)
        print("================================")

        for student in self.students:
            student.display_info()
            print("----------------------------")

# Main program

# Subject object
subject1 = Subject("LN01_CAP 101", "Capstone Project 1")

# Student object
student1 = Student("23LN5707", "Ericka Joy Palma", "IV-BSIT-B", subject1, 90)
student2 = Student("23LN5708", "Mai Mai", "IV-BSIT-B", subject1, 85)
student3 = Student("23LN5709", "Lana Del Rey", "IV-BSIT-B", subject1, 88)

# Section object
section1 = Section("IV-BSIT-B")


# Add the students to the section
section1.add_student(student1)
section1.add_student(student2)
section1.add_student(student3)

# Update one student
print("UPDATING STUDENT INFORMATION")
student1.update_info("Ericka Joy Tiramiso", "IV-BSIT-B")
student1.update_grade(95)

# Test an invalid grade
student2.update_grade(150)

# Display all students
print("\nDISPLAYING ALL STUDENTS")
section1.display_student()




# Class: blueprint used to create objects.
# Object: actual instance of a class.
# Attribute: information or data of an object
# Methods: functions defined inside a class.
# __init__():  Initializes an object's attributes
# self: refers to the current object. access the method's attribute using self.
# Private: we should access or change the grade through methods
