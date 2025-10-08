# Besic of class inheritance 
class Aminal:
    def __init__(self, name ):
        self.name  = name
    def speak(swlf):
        print("Aminal makes a sound")

# Drived (chiled) class 
class Dog(Aminal):
    def speak(self):
        print(f"{self.name} says Woof!")

#Another drived class 
class Cat(Aminal):
    def speak(self):
        print(f"{self.name} says Meow!")

#Create obj 
dog  = Dog("Tommy")
cat = Cat("Kitty")

#Call their methods
dog.speak()
cat.speak()