#Day 1 of learning Python

print("Hello, World!")
name = 'Anmol'
age = 18
print(name)
print(age)
a = 1999
b = 9999
sum = a + b
print("Addition is:", sum)
university = "GHRSTU"
print("I'm enrolled in", university)


#Day 2 of learning Python


course = "BTECH AIE"
print("I'm studying", course)
first = int(input("enter first : "))
second = int(input("enter second : "))

print("sum =", first + second)

side = float (input("enter square side : "))

print("area =", side * side)

a = float(input("enter first : "))
b = float(input("enter second : "))

print("avg =", (a+b)/2)

a = int(input("enter first : "))
b = int(input("enter second : "))

print(a >= b)

#Day 3 of learning Python

name = input("enter your name : ")
print("length of your name is :", len(name))

str = "python is a programming language to program"
print(str.count("p"))

mark = int(input("enter your mark : "))
if mark < 0 or mark > 100:
    print("Invalid mark, Please enter a mark between 0 and 100.")
elif mark >= 75:
    print("A+")
elif mark >= 60:
    print("B")
elif mark >= 34:
    print("C")
    print("You need to improve!")
else:
    print("Fail")
    print("Not eligible for next class")

num = int(input("Enter a number :"))
if num % 2 == 0:
    print(num, "is an even number.")
else:
    print(num, "is an odd number.")

a = int(input("Enter number:"))
if (a % 6 == 0):
    print("Multiple of 6")
else:
    print("Not a multiple of 6")