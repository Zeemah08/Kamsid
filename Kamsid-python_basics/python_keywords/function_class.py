#!/usr/bin/env python3
# Write a script that demonstrates the use of Function and Class keywords.

class Person:
    def __init__(self, name, age, hobbies):
        self.__name = name
        self.__age = age
        self.__hobbies = hobbies

    def class_status(self):
        print("class instantiated \nFunction returned successfully!")
        return 
        

person = Person("Aro", 21, "Coding")
person.class_status()
