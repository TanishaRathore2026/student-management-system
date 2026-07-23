import json
from abc import ABC, abstractmethod
from pathlib import Path

database = "school_data.json"
data = {"students":[],"teachers":[]}

if Path(database).exists():
    with open(database,'r') as f:
        content = f.read()
        if content:
            data = json.loads(content)

def save():
    with open(database,"w") as f:
        json.dump(data,f,indent=4)
        
class Persons(ABC):
    @abstractmethod
    def get_roles(self):
        pass

    @abstractmethod
    def register(self):
        pass

    
    


    @staticmethod
    def validate_email(email):
        if "@" in email and "." in email:
            return True
        else:
            False


class Student(Persons):
    def get_roles(self):
        return "Student"
    
    def register(self):
        name = input("Tell me your name :- ")
        age = int(input("Tell me your age :- "))
        email = input("Tell me your mail :- ")
        roll_no = input("Tell your roll number :- ")

        if not Persons.validate_email(email):
            print("Invalid Email")
            return
        
        for i in data['students']:
            if i['roll_no'] == roll_no:
               print("Student already exit")
               return

        data['students'].append({
            "name" : name,
            "age" : age,
            "email" : email,
            "roll_no" : roll_no,
            "grades" : {}
        })
        save()
        print(f"Student {name} registered")

    def show_details(self):
        roll_no = input("Enter your roll number :- ")
        for s in data['students']:
            if s['roll_no'] == roll_no:
                grades = s['grades']
                avg = sum(grades.values()) / len(grades) if grades else 0

                print(f"\n Name : {s['name']}")
                print(f" Roll no : {s['roll_no']}")
                print(f" Grades : {grades}")
                print(f" Average : {avg:.1f}")
                return



    def add_grade(self):
        roll_no = input("Enter the roll number :- ")
        subject = input("Subject : ")
        marks = float(input("Marks :- "))

        for i in data['students']:
            if i["roll_no"] == roll_no:
                i['grades'][subject] = marks
                save()
                print("Grade added successfully")
                return
        print("Student not found")



class Teacher(Persons):
    def get_roles(self):
        return "Teacher"


    def register(self):
        name = input("Tell me your name :- ")
        age = int(input("Tell me your age :- "))
        email = input("Tell me your mail :- ")
        subject = input("Subject : ")
        emp_id = input("Tell your emp_id number :- ")

        if not Persons.validate_email(email):
            print("Invalid Email")
            return

        for i in data['teachers']:
            if i['emp_id'] == emp_id:
                print("Student already exit")
                return

        data['teachers'].append({
            "name" : name,
            "age" : age,
            "email" : email,
            "subject" : subject,
            "emp_id" : emp_id,
        })
        save()
        print(f"Teacher {name} registered")

    def show_details(self):
        emp_id = input("Enter your employee id :- ")
        for t in data['teachers']:
            if t['emp_id'] == emp_id:
                print(f"\n Name : {t['name']}")
                print(f" Emp id : {t['emp_id']}")
                print(f"Subject : {t['subject']}")
                return
        print("Teacher not found")


stud = Student()
tech = Teacher()


print("press 1 to register a student")
print("press 2 to register a teacher")
print("press 3 to add grades")
print("press 4 to show a student detail")
print("press 5 to show a teacher detail")

choice = int(input("Please tell your choice :- "))
if choice == 1:
    stud.register()

elif choice == 2:
    tech.register()

elif choice == 3:
    stud.add_grade()

elif choice == 4:
    stud.show_details()

elif choice == 5:
    tech.show_details()