#!/usr/bin/env python3
# Write a script that checks whether modifying one variable affects another when both initially reference the same object.

x = 1
y = x
y = y + 1
print(x)
print(y)
