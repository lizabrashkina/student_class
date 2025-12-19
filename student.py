class Student:
    def __init__(self, name, student_id, grades = []):
        self.name = name
        self.id = student_id
        self.grades = grades
    def add_grade(self, grade):
        self.grades.append(grade)
        return self.grades
    
    def get_average(self):
        average = sum(self.grades) / len(self.grades)
        return average

    def display_info(self):
        average = self.get_average()
        print(f"Your name - {self.name}")
        print(f"Your student ID - {self.id}")
        print(f"Your average grade - {average}")

student_1 = Student("Kevin", "s55930234")

student_1.add_grade(85)
student_1.add_grade(90)
student_1.add_grade(75)
student_1.add_grade(85)
student_1.display_info()