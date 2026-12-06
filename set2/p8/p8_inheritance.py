# Name: ERICKA JOY C. PALMA
# Section: IV-BSIT-B
# Activity: P8: Inheritance and Polymorphism
# Date: December 2026


# a simple program that represents different people in a school using inheritance and polymorphism. (Person, STudent, Teacher)

# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Displays a general introduction
    def introduce(self):
        print("Hello! My name is", self.name)
        print("I am", self.age, "years old.")


# Student class (Child class)
class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    # Overrides the parent's introduce() method
    def introduce(self):
        print("\nHello! I am", self.name)
        print("Age:", self.age)
        print("Student ID:", self.student_id)
        print("Course:", self.course)


# Teacher class (Child class)
class Teacher(Person):
    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    # Overrides the parent's introduce() method
    def introduce(self):
        print("\nHello! I am", self.name)
        print("Age:", self.age)
        print("Subject I teach:", self.subject)


# Student objects
student1 = Student("Lana Del Rey", 20, "23LN5706", "BSIT")
student2 = Student("Ericka Palma", 21, "23LN5707", "BSIT")

# Teacher object
teacher1 = Teacher("Mr. Ferrer", 20, "Python Programming")

# Store different objects in one list
people = [student1, student2, teacher1]

# Demonstrate polymorphism
print("===== PERSON INTRODUCTIONS =====")

for person in people:
    person.introduce()


# Explanation: Student and Teacher are both types of person, that is inheritance.
# But pwede nila ipakilala ang kanilang sarili in different ways, as a teacher or as a student.
# And that is polymorphism.