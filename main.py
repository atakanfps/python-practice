# This is my first Python script
print("Hello, World!")

name = "Mert"
print(f"Hello, {name}!")

def greet(person):
    return f"Hello, {person}!"

print(greet("World"))

def add(a, b):
    return a + b

print("2 + 3 =", add(2, 3))

age = 20
if age >= 18:
    print("You are an adult.")
else:
    print("You are a minor.")

for i in range(5):
    print("Number:", i)

from utils import square
print("Square of 5 is", square(5))
