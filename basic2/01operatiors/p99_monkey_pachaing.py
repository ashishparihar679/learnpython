# monkey patching
class Student:
    def study(self):
        print("student studying python")
        
def new_study(self):
    print("student studying java")

Student.study=new_study

s=Student()
s.study()