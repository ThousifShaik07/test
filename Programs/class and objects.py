class animal:
    def __init__(self,name,breed):
        self.name = name
        self.breed = breed
    def bark(self):
        print("Woof!!!")
    def meow(self):
        print("Meow Meow!!")
dog = animal("Tony","German Shepward")

print("The Dog name",dog.name)
print("The Breed Name",dog.breed)
dog.bark()

cat = animal("Stark","Persian")
print("The Cat name",cat.name)
print("The Breed Name",cat.breed)
cat.meow()

