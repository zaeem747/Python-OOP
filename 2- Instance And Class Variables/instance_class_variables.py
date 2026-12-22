class Student:
    # class variable
    school = "Your School"
    # blueprint
    def __init__(self, name, marks, attendance):
        self.name = name #instance variable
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
print(stu1.school)
print(stu1.calculate_marks())