import random

class Human:

    def __init__(self, name, age, height, weight):
        self.name = name
        self.age = age
        self.height = height
        self.weight = weight

    def show_human_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Height:", self.height)
        print("Weight:", self.weight)

class Student(Human):
    def __init__(self, name, age, height, weight,student_id, major):
        super().__init__(name, age, height, weight)
        self.student_id = student_id
        self.major = major
        self.semesters = []
        self.total_credits = 0
        self.passed_credits = 0
        self.overall_average = 0
        self.status = "Active"
    def calculate_semester_average(self, courses):

        total_points = 0
        total_units = 0

        for course in courses:
            total_points += course["grade"] * course["credits"]
            total_units += course["credits"]

        if total_units == 0:
            return 0

        return total_points / total_units

    def add_semester(self, semester_number, courses):
        total_units = sum(course["credits"] for course in courses)
        average = self.calculate_semester_average(courses)
        passed_units = 0
        for course in courses:
            if course["grade"] >= 10:
                course["result"] = "PASS"
                passed_units += course["credits"]
            else:
                course["result"] = "FAIL"

        if average > 10:
            semester_status = "Passed"
        else:
            semester_status = "Failed"
        semester = {
            "semester_number": semester_number,"courses": courses,"average": average,
            "total_credits": total_units,"passed_credits": passed_units,"status": semester_status}
        self.semesters.append(semester)
        self.refresh_academic_records()

    def refresh_academic_records(self):
        self.total_credits = 0
        self.passed_credits = 0
        total_points = 0
        total_units = 0
        for semester in self.semesters:
            semester_points = 0
            semester_units = 0
            semester_passed_units = 0
            for course in semester["courses"]:
                grade = course["grade"]
                credits = course["credits"]
                semester_points += grade * credits
                semester_units += credits
                if grade >= 10:
                    course["result"] = "PASS"
                    semester_passed_units += credits
                else:
                    course["result"] = "FAIL"
            if semester_units > 0:
                semester_average = semester_points / semester_units
            else:
                semester_average = 0
            semester["average"] = semester_average
            semester["total_credits"] = semester_units
            semester["passed_credits"] = semester_passed_units
            if semester_average > 10:
                semester["status"] = "Passed"
            else:
                semester["status"] = "Failed"
            self.total_credits += semester_units
            self.passed_credits += semester_passed_units
            total_points += semester_points
            total_units += semester_units
        if total_units > 0:
            self.overall_average = total_points / total_units
        else:
            self.overall_average = 0

    def update_grade(self, semester_number, course_name, new_grade):
        if not 0 <= new_grade <= 20:
            print("Grade must be between 0 and 20.")
            return False
        for semester in self.semesters:
            if semester["semester_number"] == semester_number:
                for course in semester["courses"]:
                    if course["name"].lower() == course_name.lower():
                        course["grade"] = new_grade
                        self.refresh_academic_records()
                        print("Grade updated successfully.")
                        return True
        print("Semester or course not found.")
        return False

    def is_graduated(self):
        if len(self.semesters) != 8:
            return False
        for semester in self.semesters:
            if semester["status"] != "Passed":
                return False
        if self.passed_credits < 72:
            return False
        return True

    def show_transcript(self):
        self.refresh_academic_records()
        print("\n" + "=" * 65)
        print("STUDENT TRANSCRIPT")
        print("=" * 65)
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Major:", self.major)
        print("Age:", self.age)
        print("Student Status:", self.status)
        if len(self.semesters) == 0:
            print("\nNo academic records yet.")
        for semester in self.semesters:
            print("\n" + "-" * 65)
            print("Semester:", semester["semester_number"])
            print("-" * 65)
            print( f"{'Course':25}"
                   f"{'Credits':10}"
                   f"{'Grade':10}"
                   f"{'Result':10}")
            for course in semester["courses"]:
                print(
                    f"{course['name']:25}"
                    f"{course['credits']:<10}"
                    f"{course['grade']:<10.2f}"
                    f"{course['result']:<10}"
                )
            print("-" * 65)
            print("Semester Average:",round(semester["average"], 2))
            print("Selected Credits:",semester["total_credits"])
            print("Passed Credits:",semester["passed_credits"])
            print("Semester Result:",semester["status"])
        print("\n" + "=" * 65)
        print("Total Selected Credits:", self.total_credits)
        print("Total Passed Credits:", self.passed_credits)
        print("Overall Average:",round(self.overall_average, 2))
        if self.is_graduated():
            print("Graduation Status: GRADUATED")
        else:
            print("Graduation Status: NOT GRADUATED")
        print("=" * 65)

class University:
    def __init__(self):
        self.departments = {
            "Electrical Engineering": [],
            "Mechanical Engineering": [],
            "Computer Engineering": [],
            "Electronics Engineering": [] }
        self.archived_students = {}
        self.used_ids = set()
        self.first_names = [
            "Ali", "Reza", "Amir", "Arman", "Daniel",
            "David", "Michael", "John", "Alex", "Ryan",
            "Kevin", "Robert", "James", "Adam", "Lucas",
            "William", "Thomas", "Henry", "Ethan", "Noah"
        ]

        self.last_names = ["Akhondi", "Sajjadi", "Nouri", "Fadavi","Ghorbani",
                           "Ahmadi", "Ebrahimi", "Sancholi","Azizi", "Bonaii",
                           "Rostami", "Ahmadzadeh","Amiri", "Mousavi", "Hassanpour", "Ameri",
                           "Naderi", "Mohammadpour", "Esapour", "Kermani"]

        self.course_catalog = {
            "Electrical Engineering": ["Circuit Analysis","Electronics","Electrical Machines","Power Systems",
                "Control Systems","Digital Logic","Signals and Systems","Electrical Measurements"],

            "Mechanical Engineering": ["Engineering Mechanics","Thermodynamics","Fluid Mechanics",
                            "Machine Design","Heat Transfer","Dynamics","Manufacturing","Material Science"],

            "Computer Engineering": ["Python Programming","Data Structures","Algorithms",
                "Computer Networks","Operating Systems","Database Systems","Computer Architecture",
                "Artificial Intelligence"],

            "Electronics Engineering": ["Analog Electronics","Digital Electronics","Microprocessors",
                "Microcontrollers","Electronic Circuits","Communication Systems","Semiconductor Devices",
                "PCB Design"]
        }

    def generate_student_id(self):
        while True:
            random_number = str(
                random.randint(0, 99999999999)
            ).zfill(11)

            student_id = "042" + random_number

            if student_id not in self.used_ids:

                self.used_ids.add(student_id)

                return student_id

    def generate_name(self):

        first = random.choice(self.first_names)
        last = random.choice(self.last_names)

        return first + " " + last

    def add_new_student(self, name, age, height,weight, major):
        if major not in self.departments:
            print("Major does not exist.")
            return None

        student_id = self.generate_student_id()

        student = Student(name,age,height,weight,student_id,major)
        self.departments[major].append(student)
        print("\nStudent added successfully.")
        print("Name:", student.name)
        print("Student ID:", student.student_id)
        return student

    def find_student(self, student_id):
        for students in self.departments.values():
            for student in students:
                if student.student_id == student_id:
                    return student
        return None

    def find_any_student(self, student_id):
        student = self.find_student(student_id)
        if student is not None:
            return student

        if student_id in self.archived_students:
            return self.archived_students[student_id]["student"]

        return None

    def create_students(self):
        for major in self.departments:
            for i in range(20):
                name = self.generate_name()
                age = random.randint(18, 25)
                height = random.randint(160, 190)
                weight = random.randint(50, 95)
                self.add_new_student(name,age,height,weight,major)
        print("\n80 students have been created.")

    def get_allowed_credits(self, student, semester_number):
        if semester_number == 1:
            return 18
        previous_semester = student.semesters[-1]
        if previous_semester["average"] >= 14:
            return 24
        return 18

    def generate_courses(self, student, semester_number):
        allowed_credits = self.get_allowed_credits(student,semester_number)

        number_of_courses = allowed_credits // 3
        subjects = self.course_catalog[student.major]
        selected_subjects = random.sample(subjects,number_of_courses)
        courses = []
        for subject in selected_subjects:
            grade = random.randint(7, 20)
            course = {
                "name": subject,
                "credits": 3,
                "grade": grade
            }
            courses.append(course)
        return courses

    def run_semesters(self):
        for students in self.departments.values():
            for student in students:
                for semester_number in range(1, 9):
                    courses = self.generate_courses(
                        student,
                        semester_number
                    )

                    student.add_semester(
                        semester_number,
                        courses
                    )

        print("\nAll 8 semesters have been simulated.")

    def show_all_transcripts(self):
        for students in self.departments.values():

            for student in students:

                student.show_transcript()

    def show_top_students(self):

        print("\n" + "=" * 65)
        print("TOP STUDENTS OF EACH DEPARTMENT")
        print("=" * 65)

        for major, students in self.departments.items():

            graduates = []

            for student in students:

                if student.is_graduated():
                    graduates.append(student)

            graduates.sort(
                key=lambda student: student.overall_average,
                reverse=True
            )

            print("\nMajor:", major)

            if len(graduates) == 0:
                print("No graduated students.")
                continue

            for index, student in enumerate(graduates[:2], start=1):

                print("\nRank:", index)
                print("Name:", student.name)
                print("Student ID:", student.student_id)

                print(
                    "Average:",
                    round(student.overall_average, 2)
                )

                print(
                    "Passed Credits:",
                    student.passed_credits
                )

        print("\n" + "=" * 65)

    def archive_student(self, student_id, reason):
        allowed_reasons = [
            "Guest",
            "Expelled",

"Transferred",
            "On Leave",
            "Deceased"
        ]

        if reason not in allowed_reasons:
            print("Invalid archive reason.")
            print("Allowed reasons:", allowed_reasons)
            return False

        student = self.find_student(student_id)

        if student is None:
            print("Active student not found.")
            return False

        self.departments[student.major].remove(student)

        student.status = reason

        self.archived_students[student_id] = {
            "student": student,
            "reason": reason
        }

        print("\nStudent archived successfully.")
        print("Name:", student.name)
        print("Reason:", reason)

        return True

    def restore_student(self, student_id):

        if student_id not in self.archived_students:
            print("Archived student not found.")
            return False

        record = self.archived_students[student_id]

        student = record["student"]
        reason = record["reason"]

        if reason not in ["On Leave", "Guest"]:
            print("This student cannot be restored automatically.")
            return False

        student.status = "Active"

        self.departments[student.major].append(student)

        del self.archived_students[student_id]

        print("\nStudent restored successfully.")
        print("Name:", student.name)

        return True

    def show_archived_students(self):
        print("\n" + "=" * 65)
        print("ARCHIVED STUDENTS")
        print("=" * 65)

        if len(self.archived_students) == 0:
            print("No archived students.")
            return

        for student_id, record in self.archived_students.items():

            student = record["student"]

            print("\nName:", student.name)
            print("Student ID:", student_id)
            print("Major:", student.major)
            print("Reason:", record["reason"])

    def show_statistics(self):
        print("\n" + "=" * 50)
        print("UNIVERSITY STATISTICS")
        print("=" * 50)

        total_active = 0

        for major, students in self.departments.items():

            print(major + ":", len(students))

            total_active += len(students)

        print("Active Students:", total_active)
        print("Archived Students:", len(self.archived_students))
        print("Total Registered IDs:", len(self.used_ids))

def main():
    university = University()
    university.create_students()
    university.run_semesters()
    university.show_statistics()
    while True:

        print("\n\n========== UNIVERSITY MENU ==========")

        print("1. Show all student transcripts")
        print("2. Show top students")
        print("3. Add a new student")
        print("4. Update student grade")
        print("5. Archive a student")
        print("6. Restore a student")
        print("7. Show archived students")
        print("8. Show university statistics")
        print("9. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            university.show_all_transcripts()


        elif choice == "2":

            university.show_top_students()

        elif choice == "3":
            name = input("Enter student name: ")

            age = int(input("Enter age: "))
            height = float(input("Enter height: "))
            weight = float(input("Enter weight: "))

            print("\nAvailable majors:")

            for major in university.departments:
                print("-", major)

            major = input("Enter major: ")

            university.add_new_student(name,age,height,weight,major)

        elif choice == "4":
            student_id = input("Enter student ID: ")
            student = university.find_any_student(student_id)

            if student is None:
                print("Student not found.")

            else:

                semester_number = int(
                    input("Enter semester number: ")
                )

                course_name = input("Enter course name: ")

                new_grade = float(
                    input("Enter new grade: ")
                )

                student.update_grade(
                    semester_number,
                    course_name,
                    new_grade
                )

        elif choice == "5":

            student_id = input("Enter student ID: ")

            print("\nReasons:")
            print("Guest")
            print("Expelled")
            print("Transferred")
            print("On Leave")
            print("Deceased")

            reason = input("Enter reason exactly: ")

            university.archive_student(
                student_id,
                reason
            )

        elif choice == "6":

            student_id = input("Enter student ID: ")

            university.restore_student(student_id)

        elif choice == "7":

            university.show_archived_students()


        elif choice == "8":

            university.show_statistics()

        elif choice == "9":

            print("University system closed.")
            break

        else:

            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()