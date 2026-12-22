from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Dog🐕 is Barking.......")

class Cat(Animal):
    def sound(self):
        print("Cat🐈 is Meowing.....")

animals = [Dog(), Cat()]
for a in animals:
    a.sound()