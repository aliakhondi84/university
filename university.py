
import random
class Human:
    def __init__(self, first_name, last_name, age):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
    def show_info(self):
        print("First Name:", self.first_name)
        print("Last Name:", self.last_name)
        print("Age:", self.age)

class Student(Human):
    def __init__(self, first_name, last_name, age,student_id, major, degree):
        super().__init__(first_name, last_name, age)
        self.student_id = student_id
        self.major = major
        self.degree = degree
        self.courses = {}
   
    def add_course(self, course_name, score):
        if not 0 <= score <= 20:
            print("Invalid score! Score must be between 0 and 20.")
            return
        if course_name in self.courses:
            print("This course already exists.")
            return
        self.courses[course_name] = score
        print("Course added successfully!")

    def remove_course(self, course_name):
        if course_name in self.courses:
            del self.courses[course_name]
            print("Course removed successfully!")
        else:
            print("Course not found.")
   
    def edit_score(self, course_name, new_score):
        if course_name not in self.courses:
            print("Course not found.")
            return
        if not 0 <= new_score <= 20:
            print("Invalid score!")
            return
        self.courses[course_name] = new_score
        print("Score updated successfully!")
  
    def calculate_average(self):
        if not self.courses:
            return 0
        return sum(self.courses.values()) / len(self.courses)
    def academic_status(self):
        if not self.courses:
            return "No Grades"
        average = self.calculate_average()
        if average < 10:
            return "Failed"
        elif average < 12:
            return "Conditional Pass"
        return "Passed"

    def show_report(self):
        print("\n========== STUDENT REPORT ==========")
        self.show_info()
        print("Student ID:", self.student_id)
        print("Major:", self.major)
        print("Degree:", self.degree)
        print("\nCourses:")
        if not self.courses:
            print("No courses registered.")
        for course, score in self.courses.items():
            print(course, ":", score)
        print("------------------------------------")
        print("Average:", round(self.calculate_average(), 2))
        print("Status:", self.academic_status())
        print("------------------------------")

class University:
    MAX_STUDENTS = 20
    def __init__(self):
        self.students = []
        self.removed_students = []
   
    def generate_student_id(self):
        while True:
            random_number = random.randint(10000000000,99999999999)
            student_id = "042" + str(random_number)
            if not any(
                s.student_id == student_id
                for s in self.students + self.removed_students):
                return student_id
            
    def find_student(self, student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
        return None
  
    def add_student(self):
        if len(self.students) >= self.MAX_STUDENTS:
            print("University capacity is full!")
            return
        print("\n--- NEW STUDENT REGISTRATION ---")
        first_name = input("First Name: ")
        last_name = input("Last Name: ")
        try:
            age = int(input("Age: "))
        except ValueError:
            print("Invalid age!")
            return
        if age <= 0:
            print("Age must be positive.")
            return
        major = input("Major: ")
        degree = input("Degree: ")
        student_id = self.generate_student_id()
        student = Student(first_name,last_name,age, student_id,major,degree)
        self.students.append(student)
        print("\nStudent successfully registered!")
        print("Student ID:", student_id)

    def remove_student(self):
        student_id = input("Enter Student ID: ")
        student = self.find_student(student_id)
        if student is None:
            print("Student not found.")
            return
        print("Student:",student.first_name,student.last_name)
        reason = input("Removal reason (Death / Withdrawal / Transfer / Other): " )
        confirm = input("Confirm removal? (y/n): ")
        if confirm.lower() == "y":
            self.students.remove(student)
            self.removed_students.append({"student": student,"reason": reason})
            print("Student removed successfully!")
        else:
            print("Operation cancelled.")
    
    def search_student(self):
        student_id = input("Enter Student ID: ")
        student = self.find_student(student_id)
        if student:
            student.show_report()
        else:
            print("Student not found.")
    
    def show_all_students(self):
        if not self.students:
            print("No students registered.")
            return
        print("\n========== STUDENT LIST ==========")
        for student in self.students:
            print(student.student_id,"-",student.first_name,student.last_name)
        print("----------------------------------")
        print("Total Students:", len(self.students))
        print("Available Capacity:",
              self.MAX_STUDENTS - len(self.students))
   
    def show_removed_students(self):
        if not self.removed_students:
            print("No removed students.")
            return
        print("\n========== REMOVED STUDENTS ==========")
        for record in self.removed_students:
            student = record["student"]
            print(student.student_id,"-",student.first_name,student.last_name)
            print("Reason:", record["reason"])
            print("--------------------------------------")

    def add_course_to_student(self):
        student_id = input("Enter Student ID: ")
        student = self.find_student(student_id)
        if student is None:
            print("Student not found.")
            return
        course_name = input("Course Name: ")
        try:
            score = float(input("Score: "))
        except ValueError:
            print("Invalid score!")
            return
        student.add_course(course_name, score)
   
    def edit_student_score(self):
        student_id = input("Enter Student ID: ")
        student = self.find_student(student_id)
        if student is None:
            print("Student not found.")
            return
        course_name = input("Course Name: ")
        try:
            new_score = float(input("New Score: "))
        except ValueError:
            print("Invalid score!")
            return
        student.edit_score(course_name, new_score)
    
    def remove_course_from_student(self):
        student_id = input("Enter Student ID: ")
        student = self.find_student(student_id)
        if student is None:
            print("Student not found.")
            return
        course_name = input("Course Name: ")
        student.remove_course(course_name)
    
    def menu(self):
        while True:
            print("""
1. Add New Student
2. Remove Student
3. Search Student
4. Show All Students
5. Add Course and Score
6. Edit Student Score
7. Remove Course
8. Show Removed Students
9. Exit
-------------------------------------""")
            choice = input("Your Choice: ")
            if choice == "1":
                self.add_student()
            elif choice == "2":
                self.remove_student()
            elif choice == "3":
                self.search_student()
            elif choice == "4":
                self.show_all_students()
            elif choice == "5":
                self.add_course_to_student()
            elif choice == "6":
                self.edit_student_score()
            elif choice == "7":
                self.remove_course_from_student()
            elif choice == "8":
                self.show_removed_students()
            elif choice == "9":
                print("Program terminated.")
                break
            else:
                print("Invalid choice! Try again.")
university = University()
university.menu()
