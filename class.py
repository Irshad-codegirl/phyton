class Student:
    name = ""
    rollnumber = ""

    def get_student(self):
        self.name = input("Name Please: ")
        self.rollnumber = input("Roll Number Please: ")
    
    def display_student(self):
        print(f"Name = {self.name}")
        print(f"Roll Number = {self.rollnumber}")
s1 = Student()

s1.get_student()
s1.display_student()