# monkey patching
class Student:
    def study(self):
        print("studying")
        
def play(self):
    print("playing")

Student.play=play

s=Student()

Student.study = play
s.study()
s.play()