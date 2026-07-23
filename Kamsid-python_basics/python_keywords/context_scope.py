#!/usr/bin/env python3
# Write a script that demonstrates the more complex variable rules utilizing Scope and Context Management keywords.

x = 10  # global variable


def change_x():
    local = 90              # an enclosing variable (a non-local variable)

    global x                # using the global keyword to modify the global variable x
    x = 15

    def modify_local():
        nonlocal local      # using the nonlocal keyword to modify the enclosing variable local
        local = 900
        return local

    print(modify_local())
    print(local)            # prints the modified value of local

    return x                # returns the modified value of the global variable x


print(change_x())

# using keywords from context management to handle file operations


class SimpleManager:
    def __enter__(self):
        print("this runs when entering the context")
        return " Useable data"  # returning a value that can be used within the context

    def __exit__(self, exc_type, exc_value, exc_tb):
        print("this runs when exiting the context")


with SimpleManager() as data:
    # prints the value returned by __enter__() and assigned to data
    print(f"Inside the context: {data}")
