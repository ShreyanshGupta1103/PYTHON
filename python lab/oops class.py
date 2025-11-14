#class
#class Car:
#    def __init__(self,brand,color):
#        self.brand = brand # Attribute 
#        self.color = color # Attribute

#    def drive(self): # Method
#        print(f"{self.color} {self.brand} is driving")
    #Object
#car1 = Car("BMW","Blue")
#car2 = Car("Tesla","Red")


#car1.drive()
#car2.drive()



 
#class Person:
#    def __init__(self, name, age):
#        self.name = name              
#        self._age = age              

#p1=Person("Shreyansh",20)
#print(p1.name)
#print(p1._age)



#class Animal:
#    def speak(self):
#        print("Animal speaks")


#class Dog(Animal):
#    def speak(self):
#        print("Dog barks 🐶")


#dog = Dog()
#dog.speak()



class Cat:
    def sound(self):
        return"Meow🐱"

class Dog:
    def sound(self):
        return"Woof🐶"

#Polymorphism in action 
for animal in [Cat(), Dog()]:    
    print(animal.sound())


class Animal:
    def speak(self):
        print("Animal  make different sound")

class Dog(Animal):
    def speak(self):
        print("Dog barks")

class Cat(Animal):
    def speak(self):
        print("Cat meows")
for pet in (Dog(),Cat()):
    pet.speak()



