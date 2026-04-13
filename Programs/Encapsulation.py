class employee:
    def __init__(self,name,salary):
        self.name = name       #public
        self.__salary = salary #private (encapsulated)

    def get_salary(self):
        return self.__salary
    
    def set_salary(self,amount):
        if amount > 0:
            self.__salary = amount
        else : 
            print("invalid salary")

emp  = employee("Thousif",35000)

print(emp.name)
print(emp.get_salary())
#emp.__salary(1000) # ❌ Error: AttributeError
emp.set_salary(32000)
print(emp.get_salary()) #32000


    
