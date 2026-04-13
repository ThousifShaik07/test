class cat:
    def sound(self):
        print("Meow")

class dog:
    def sound(self):
        print("Whoof!!")

def make_sound(animal):
    animal.sound()

make_sound(cat())
make_sound(dog())
