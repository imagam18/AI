# Instance variable and Method
class Dog:
    #Constructor
    def __init__(self,name,age):
        self.name = name
        self.age = age
    # Methods
    def bark(self):
        print(f"{self.name}  says Woof")

# intializing the dog class by the object
dog1 = Dog("pappi",2)
print(dog1.name)
dog1.bark()

#Inheritence
class Car:  
    def __init__(self,name,door,enginetype):
        self.name = name
        self.door =door
        self.enginetype = enginetype
        
    def drive(self):
        print(f"The person driving the {self.name}")

person1 = Car("BMW",2,"V6")

person1.drive()

class E20(Car):
    def __init__(self,year,country,name,door,enginetype):
        super().__init__(name,door,enginetype)
        self.year =year
        self.country = country
        
    def checkE20(self):
        if self.year > 2018:
            print(f"Your Car is E20 verifed {self.name}")
        else:
            print("change your Car immediatly")
            
person2 = E20(2020,"India","BMW",2,"V8")
person2.checkE20()


#Multiple Inhertitance
class Animal:
    def __init__(self,name):
        self.name = name
    
    def speak(self):
        print(f"The {self.name} says wofff!!")

class Pet:
    def __init__(self,owner):
        self.owner =owner
        

#Drive class
class Dog(Animal,Pet):
    def __init__(self, name,owner,origin):
        Animal.__init__(self,name)
        Pet.__init__(self,owner)
        self.origin =origin

    def speak(self):
            print(f"The {self.name} says wofff!! and his owner {self.owner}")
            
dog  =Dog("Lucy","Agam","India")

dog.speak()

# Polymorphism
class Dogg:
    def sound(self):
        print("Dog Bark")

class Cat:
    def sound(self):
        print("Cat meow")
        
d = Dogg()
c = Cat()

c.sound()
d.sound()


# Method overriting -> Child classes ne usi method ko apne according redefine kar diya. Isko method overriding kehte hain.

class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

a = Animal()
d = Dog()
c = Cat()

a.sound()
d.sound()
c.sound()

# Duck typing -> 
class Dog:
    def sound(self):
        print("Barking")

class Cat:
    def sound(self):
        print("Meowing")

def make_sound(animal):
    animal.sound()

make_sound(Dog())
make_sound(Cat())

#Encapsulation
"""
Encapsulation is the process of wrapping data (variables) 
and methods (functions) into a single unit (class) and controlling access to that data.
"""

class BankAccount:

    def __init__(self, balance):
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Money deposited successfully")

    def get_balance(self):
        return self.__balance


# Creating object
account = BankAccount(10000)

account.deposit(5000)

print("Current Balance:", account.get_balance())


# We uses the getter and setter method to work in private
"""Getter: Used to read data.
Setter: Used to update data with validation."""

class Student:

    def __init__(self, marks):
        self.__marks = marks

    def get_marks(self):
        return self.__marks

    def set_marks(self, marks):
        if 0 <= marks <= 100:
            self.__marks = marks
        else:
            print("Invalid marks")


s = Student(80)

print(s.get_marks())

s.set_marks(95)

print(s.get_marks())

s.set_marks(150)