#a=["Rachit","Shreyansh","ABC"]
#print(a)

#print(a[1:2])

#a=(1,"Rachit","Vansh","xyz")
#print(a[:2])


#Sets:are used to store the multiple values in the single variable but sets are unordered and unindexed

#a=(1,2,2,2,"Rachit","Shalini")
#print(a)

#Dictionary: are used to store  the multiple values in the single variable in key:value pair

#a={"Name":"Rachit","Tanishk","Shreryansh"}
#print(a["Name"])
#print(a["Age"])

#Loops:
#while Loop:

#i=11
#while i < 12:
#    i+1
#print(i)


#count=5

#while count >0:
#    if count %2 == 0
#      print(f"{count} is even")
#    else:
#        print(f"{count} is odd")
#    count-=1


#for loop:
#nums=[1,2,3,4,5,6,7,8,9]
#for num in nums:
#    if num %2 == 0:
#       print(f"{num} is even")
#    else:
#         print(f"{num} is odd")

# range:
#for i in range(1,11,2):
#    print(i)

#function
#def abc():
#    print("hello world")
#abc()

#def abc(name):
#    print(f"My name is{name}")
#abc ("Shreyansh")

#def square(num):
#    return num*num
#result = square(38)
#print("Square is",result)


#def Divide(num1,num2):
#    return num1/num2
#result = Divide(5432,345)
#print("Divide is",result)

#def Multiplication(num1,num2):
#    return num1*num2
#result = Multiplication(54*8)
#print("Multipllication is",result)

#def addition(num1,num2):
#    return num1 + num2
#result = addition(987 + 3456)
#print("addition is ",result)


#modules
#import impo
#print(impo.greet("Ramlal"))


#import random

#print("Random number between 1-10:", random.randint(1,10))
#colors = ["Red","Blue","Black","Yellow"]
#print("Random color:", random.choice(colors))


#import datetime
#today = datetime.date.today()
#print("Today's date:", today)

#now = datetime.datetime.now()
#print("Current time:",now)


#import sys 

#print("Python version:", sys.version)
#print("Platform:", sys.platform)


#import math

#print("Power of 7'3:  ",pow(7,3))
#print("Square root of 645:", math.sqrt(655))
#print("Value of pi:", math.pi)
#print("Ceil of 4.3:", math.ceil(4.3))
#print("Floor of 4.8:",math.floor(4.8))


#class Calculator:
#    def add(self,a,b):
#        return a+b 

#calc=Calculator()
#print(calc.add(5,3))

#class Calculator:
#    def divide(self,a,b):
#        return a/b 

#calc=Calculator()
#print(calc.divide(765/454))





#class abc:
#    def__init__(self,name,age)
#        self.name = name
#        self.age = age

#        p1 = abc("Shreyansh",23)
#        print(p1.name,p1.age)

#        class person:
#            x=5
#        a = Person()
#        print(a.x)

#class Person:
#    def__init__(self, name, age):
#        self.name = name
#        self.age = age 

#        def greet(self):
#            print(f"My name  is  {self.name} and I am {self}")
#result=Person("Shreyansh",23)
#result.greet()