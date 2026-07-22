#!/usr/bin/env python3
# Write a script that changes the object reference of variables, leaving old unreferenced objects eligible for garbage collection.

x = 5
y = x

x = "Geeks"
y = "Computer"

print(x)
print(y)
