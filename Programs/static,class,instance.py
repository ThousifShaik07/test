class student:
    school = "Tony University"
    def __init__(self,name,m1,m2,m3):
        self.name = name
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3
    
    def avg(self):
        return (self.m1+self.m2+self.m3) / 3
    
    @classmethod
    def School_name(cls):
        return cls.school
    
    @staticmethod
    def info():
        print("Hi man I am just a static method")
        
s1 = student("Peter",27,32,16)

print("Student name ",s1.name)
print("Marks",s1.m1,s1.m2,s1.m3,"Average",s1.avg())
print(student.School_name())
student.info()



