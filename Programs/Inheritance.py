class animal:
    def speak(self):
        print("Animal speaks")
    
class dog(animal):
    def bark(self):
        print("Woof!!")
class cat(dog):   #multi level inheritance   class cat(dog)(animal) is multiple in heritance
    def mewo(self):
        print("Meow!!")

a=cat()

a.bark()
a.mewo()
a.speak()

