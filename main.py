# While Loops = execute some code while the condition is true

name = input("Enter your name: ")

while name == "":
    print("You did not enter your name")
    name = input("Enter your name: ")
print(f"Welcome {name}")

age = int(input("Enter your age: "))

while age <= 0:
    print("You did not enter your age")
    age = int(input("Enter your age: "))
print(f"Your age is {age} years old")

food = input("Enter the food you like or to exit (q to quit): ")

while not food == "q":
    print(f"Oh you like {food}")
    food = input("Enter the food again you like or to exit (Q or q): ")
print("Good bye!")

num = int(input("Enter the number between 1 and 10"))

while num < 1 or num > 10:
    print(f"Your {num} is not valid")
    num = int(input("Enter the number between 1 and 10"))

print(f" Your number is {num}")

num = int(input("Enter the positive integer: "))
while num < 0:
    print("You entered a negative number")
    num = int(input("Enter the positive integer: "))
print("Positive number : ", num)

age = int(input("Enter your age b/w 1 and 20 : "))
while age < 1 or age > 20:
    print("Your age must be between 1 and 20")
    age = int(input("Enter your age b/w 1 and 20 : "))
print("Valid age is : ",age)


