# Function with Parameter

def greet(name):
    print("Hello", name)

greet("Vinod")


# Return Function

def add(a, b):
    return a + b

print("Sum =", add(10, 20))


# Default Parameter

def welcome(name="Guest"):
    print("Welcome", name)

welcome()
welcome("Vinod")


# Scope Example

x = 100

def demo():
    y = 50
    print("Global x =", x)
    print("Local y =", y)

demo()