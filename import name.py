class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

def display(student):
    print("\n displaying information")
    print(f"name:{student.name}")
    print(f"age:{student.age}")