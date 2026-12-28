
# Amazon ML Summer School - Week 1
# Python Fundamentals

print("Welcome to Python Basics!")

# 1. Variables and Data Types
name = "Student"
age = 18
marks = 85.5
is_learning = True

print("\n1. Variables and Data Types")
print("Name:", name)
print("Age:", age)
print("Marks:", marks)
print("Learning:", is_learning)

# 2. Input and Output
print("\n2. Input and Output")
student_name = input("Enter your name: ")
print("Hello", student_name)

# 3. Conditional Statement
print("\n3. Conditional Statement")
number = int(input("Enter a number: "))

if number > 0:
    print("Positive number")
elif number < 0:
    print("Negative number")
else:
    print("Zero")

# 4. For Loop
print("\n4. For Loop")
for i in range(1, 6):
    print(i)

# 5. While Loop
print("\n5. While Loop")
count = 1
while count <= 5:
    print(count)
    count += 1

print("\nPython Basics Completed!")
