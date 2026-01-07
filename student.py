class Student:
    def __init__(self, name, department, semester, marks):
        self.name = name
        self.department = department
        self.semester = semester
        self.marks = marks

    def calculate_average(self):
        return sum(self.marks) / len(self.marks)

    def assign_grade(self):
        avg = self.calculate_average()

        if 90 <= avg <= 100:
            return "S"
        elif 80 <= avg <= 89:
            return "A"
        elif 65 <= avg <= 79:
            return "B"
        elif 50 <= avg <= 64:
            return "C"
        elif 40 <= avg <= 49:
            return "D"
        else:
            return "F"


if __name__ == "__main__":
    name = input("Enter student name: ")
    department = input("Enter department: ")
    semester = input("Enter semester: ")

    marks = []
    for i in range(1, 4):
        marks.append(float(input(f"Enter marks for subject {i}: ")))

    student = Student(name, department, semester, marks)

    avg = student.calculate_average()
    grade = student.assign_grade()

    print("\n--- Student Result ---")
    print(f"Name       : {student.name}")
    print(f"Department : {student.department}")
    print(f"Semester   : {student.semester}")
    print(f"Average    : {avg:.2f}")
    print(f"Grade      : {grade}")
