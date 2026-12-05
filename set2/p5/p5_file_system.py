
# Name: ERICKA JOY C. PALMA
# Section: IV-BSIT-B
# Activity: P5 - Student Information File System
# Date: December 4, 2026

#01 loads existing records from student text file
def load_records():
    records = []

    try:
        with open("students.txt", "r") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 4:
                    try:
                        student = {
                            "id": data[0],
                            "name": data[1],
                            "course": data[2],
                            "average": float(data[3])
                        }
                        records.append(student)
                    except ValueError:
                        print("Invalid record found in file.")

    except FileNotFoundError:
        pass

    return records

    # with open() = save changes
    # r = means read, reads existing records
    # | = used to seperate fields sa students text file.
    # FileNotFoundError = catch situation if students.txt doesn't exist.
    # pass = allow the program to continue with an empty list.


#02 Adds a student
def add_student(records):
    print("\n--- ADD STUDENT ---")

    student_id = input("Student ID: ")

    for student in records:
        if student["id"] == student_id:
            print("\nStudent ID already exists!")
            return

    name = input("Full Name: ")
    course = input("Course/Section: ")
    average = get_average()

    student = {
        "id": student_id,
        "name": name,
        "course": course,
        "average": average
    }

    records.append(student) # adds student to the records list
    save_records(records) # saves the updated list papasok sa students.txt

    print("\nStudent record added successfully!")


#03 Displays all student records
def display_students(records):
    print("\n--- ALL STUDENT RECORDS ---")

    if not records:
        print("No student records found.")
        return

    for student in records:
        print("\nStudent ID:", student["id"])
        print("Full Name:", student["name"])
        print("Course/Section:", student["course"])
        print("General Average:", student["average"])


#04 Searches for a student using their ID
def search_student(records):
    print("\n--- SEARCH STUDENT ---")

    student_id = input("\nEnter Student ID: ")

    for student in records:
        if student["id"] == student_id:
            print("\nStudent Found!\n")
            print("Student ID:", student["id"])
            print("Full Name:", student["name"])
            print("Course/Section:", student["course"])
            print("General Average:", student["average"])
            return

    print("Student not found.")


#05 Updates an existing student record
def update_student(records):
    print("\n--- UPDATE STUDENT ---")

    student_id = input("\nEnter Student ID to update: ")

    for student in records:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print("Enter the new information.\n")

            new_id = input("New Student ID: ")

            for other in records:
                if other["id"] == new_id and other != student:
                    print("\nStudent ID already exists!")
                    return

            student["id"] = new_id
            student["name"] = input("New Full Name: ")
            student["course"] = input("New Course/Section: ")
            student["average"] = get_average()

            save_records(records)

            print("\nStudent information updated successfully!")
            return

    print("Student not found.")


#06 Saves all student records to the text file
def save_records(records):
    with open("students.txt", "w") as file:
        for student in records:
            file.write(
                f"{student['id']}|{student['name']}|"
                f"{student['course']}|{student['average']}\n"
            )

    # w = mean write. replace the old contents with the updated contents sa students text file

#07 Get valid average from the user | exception handling
def get_average():
    while True:
        try:
            average = float(input("General Average: "))

            if 0 <= average <= 100:
                return average
            else:
                print("Average must be between 0 and 100.")

        except ValueError:
            print("Invalid input! Please enter a number.")

# Sa pagkuha ng average, If user type letters instead of number, ValueError catch it instead na magcrash ang program

# Main program
records = load_records()

while True:
    print("\n================================")
    print(" STUDENT INFORMATION FILE SYSTEM")
    print("================================")

    print("\n[1] Add Student")
    print("[2] Display All Students")
    print("[3] Search Student by ID")
    print("[4] Update Student Information")
    print("[5] Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        add_student(records)

    elif choice == "2":
        display_students(records)

    elif choice == "3":
        search_student(records)

    elif choice == "4":
        update_student(records)

    elif choice == "5":
        print("Thank you for using the system!")
        break

    else:
        print("Invalid choice! Please try again.")

# ValueError : handle invalid input without program crash (imp: indicate the data type na valid)