#  Method
class Student:
    def __init__(self, name):
        self.name = name
    
    def show(self):
        print("Name:", self.name)

obj = Student("Ahmad")
obj.show()