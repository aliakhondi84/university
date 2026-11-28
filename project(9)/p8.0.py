import random
names = ["Ali", "Mohammad", "Reza", "Hossein", "Amir","Mehdi", "Sina", "Taha", "mahdi", "omid"]
families = ["Akhondi", "sajjadi", "Mohammadi", "nouri", "Karimi","GHorbani", "jamali", "Rahimi", "Mahmoudi", "Ebrahimi"]
students = []
number = 1
for name in names:
    for family in families:
        full_name = name + " " + family
        student_id = "042"
        for i in range(11):
            student_id += str(random.randint(0, 9))
        courses = []
        for j in range(8):
            code = random.randint(100, 999)
            score = random.randint(10, 20)
            courses.append([code, score])
        students.append([number, full_name, student_id, courses])
        number += 1
def sum_scores(courses):
    total = 0
    for course in courses:
        total += course[1]
    return total
def average(courses):
    return sum_scores(courses) / 8
for student in students:
    print("--------------------")
    print("", student[0])
    print("Name:", student[1])
    print("Student-id:", student[2])
    for course in student[3]:
        print("Code:", course[0], "Score:", course[1])
    print("Sum Score:", sum_scores(student[3]))
    print("Average:", average(student[3]))