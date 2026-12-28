## A class method is bound to the class and receives the class as an implicit first arugument.
class Student:
    school = "Don Bosco College"

    @classmethod
    def change_school(cls, new_school):
        cls.school = new_school


s1 = Student()
s2 = Student()

Student.change_school("KDBC")

print(s1.school)
print(s2.school)