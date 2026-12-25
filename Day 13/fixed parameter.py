## suppose you have a data for student of a school in that the school name for all students will be diff right ? 
## So we do this for a fixed data case 
class student:
    school_name="KDBC"
    name="anynomous"     ## Class attribute
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
s1=student("Aziz",78)
print(s1.school_name,s1.name,s1.marks) 
s2=student("Ushaa",98)
print(s2.school_name,s2.name,s2.marks)     
s3=student("Shanti",67)      ## Object attribute
## precidence of object att > Class attr
print(s3.school_name,s3.name,s3.marks)  
        
