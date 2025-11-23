from datetime import datetime
from statistics import mean

class Person:
    def __init__(self, person_id, name, email, phone=None):
        self.person_id = person_id
        self.name = name
        self.email = email
        self.phone = phone
        self.role = None

    def display_info(self):
        print(f"ID: {self.person_id}, Name: {self.name}, Email: {self.email}")

    def update_contact(self, email, phone):
        self.email = email
        self.phone = phone

class Student(Person):
    def __init__(self, student_id, name, email, phone=None):
        super().__init__(student_id, name, email, phone)
        self.role = "Student"
        self.courses = []
        self._grades = {}          
        self._attendance = {}      

    def register_course(self, course):
        if course not in self.courses:
            self.courses.append(course)
            print(f"{self.name} registered for {course.title}")

  
    def get_grades(self): return self._grades
    def get_attendance(self): return self._attendance

class Course:
    def __init__(self, code, title, credit_hours, lecturer=None):
        self.code = code
        self.title = title
        self.credit_hours = credit_hours
        self.lecturer = lecturer
        self.students = []

    def enroll_student(self, student):
        if student not in self.students:
            self.students.append(student)
            student.register_course(self)

    def display_details(self):
        print(f"{self.code}: {self.title}, Credits: {self.credit_hours}")
        print("Students:", ", ".join(s.name for s in self.students))

class Lecturer(Person):
   



class GradeService:
    @staticmethod
    def calculate_gpa(grades):
        points = {"A":4, "B":3, "C":2, "D":1, "E":0}
        if not grades: return 0.0
        total = sum(points.get(g, 0) for g in grades.values())
        return round(total / len(grades), 2)

    @staticmethod
    def assign_grade(student, course_code, grade):
        student.get_grades()[course_code] = grade

class AttendanceService:
    @staticmethod
    def record_attendance(student, course_code, attended):
        records = student.get_attendance().setdefault(course_code, [])
        records.append(attended)

    @staticmethod
    def calculate_rate(student):
        if not student.get_attendance(): return 0.0
        rates = []
        for records in student.get_attendance().values():
            if records:
                rates.append(sum(records)/len(records)*100)
        return round(mean(rates), 1)

class PerformanceService:
    @staticmethod
    def evaluate(student):
        gpa = GradeService.calculate_gpa(student.get_grades())
        attendance = AttendanceService.calculate_rate(student)
        print(f"GPA: {gpa}, Attendance: {attendance}%")
        if gpa >= 3.5 and attendance >= 90:
            print("Excellent performance!")
        elif gpa < 2.0 or attendance < 60:
            print("Warning: Poor performance")
        return gpa

class ReportService:
    @staticmethod
    def full_report(registrar):
        print("=== Full University Report ===")
        for c in registrar.courses:
            c.display_details()
        for l in registrar.lecturers:
            print(f"Lecturer: {l.name} teaching {len(l.courses)} courses")
        for s in registrar.students:
            PerformanceService.evaluate(s)


class Registrar:
    def __init__(self):
        self.students = []
        self.courses = []
        self.lecturers = []

    def add_student(self, s): self.students.append(s)
    def add_course(self, c): self.courses.append(c)
    def add_lecturer(self, l): self.lecturers.append(l)
    def generate_report(self):
        ReportService.full_report(self)

def main():
    reg = Registrar()
    
    GradeService.assign_grade(s1, "CS101", "A")
    GradeService.assign_grade(s2, "CS101", "A")
    AttendanceService.record_attendance(s1, "CS101", True)
  
    reg.generate_report()

if __name__ == "__main__":
    main()
