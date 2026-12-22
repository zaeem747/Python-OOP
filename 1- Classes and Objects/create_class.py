class Student:
    # blueprint
    def __init__(self, name, marks, attendance):
        self.name = name
        self.marks = marks
        self.attendance = attendance
    # method
    def calculate_marks(self):
        if self.marks >=90:
            return "A"
        elif self.marks >=70:
            return "B"
        else:
            return "C"
        
stu1 = Student("Zaeem",90,65)
print(stu1.calculate_marks())
# stu2 = Student("Abdul",78,98)
# print(stu1.name)
# print(stu2.name)