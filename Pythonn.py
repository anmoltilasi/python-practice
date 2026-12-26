# #Day 1 of learning Python


# print("Hello, World!")
# name = "Anmol Tilasi"
# course = "BTECH AIE"
# sem = "1st"
# hobby = "Not fu*king any shit"
# print("Name:", name)
# print("Course:", course)
# print("Semester:", sem)
# print("Hobby:", hobby)


# #Day 2 of learning Python


# first = int(input("enter first : "))
# second = int(input("enter second : "))
# print("sum =", first + second)

# side = float (input("enter square side : "))
# print("area =", side * side)

# a = float(input("enter first : "))
# b = float(input("enter second : "))
# print("avg =", (a+b)/2)

# a = int(input("enter first : "))
# b = int(input("enter second : "))
# print(a >= b)


# #Day 3 of learning Python


# name = input("enter your name : ")
# print("length of your name is :", len(name))

# str = "python is a programming language to program"
# print(str.count("p"))

# mark = int(input("enter your mark : "))
# if mark < 0 or mark > 100:
#     print("Invalid mark, Please enter a mark between 0 and 100.")
# elif mark >= 75:
#     print("A+")
# elif mark >= 60:
#     print("B")
# elif mark >= 34:
#     print("C")
#     print("You need to improve!")
# else:
#     print("Fail")
#     print("Not eligible for next class")

# num = int(input("Enter a number :"))
# if num % 2 == 0:
#     print(num, "is an even number.")
# else:
#     print(num, "is an odd number.")

# a = int(input("Enter number:"))
# if (a % 6 == 0):
#     print("Multiple of 6")
# else:
#     print("Not a multiple of 6")
 
 
# #DAY 4 of learning Python


# list = [99,67,35,3,9.77,3,69]
# list.append(6)
# print(list)
# list.remove(3)
# print(list)
# list.sort()
# print(list)
# list1 = ['a','d','c','b','z','f','z','g','h','i','j']
# list1.sort()
# print(list1)
# list1.reverse()
# print(list1)
# list1.insert(2,'e')
# list1.sort()
# print(list1)
# print(len(list))
# print(len(list1))
# list.remove(3)
# print(list)
# list1.remove('z')
# print(list1)
# list1.pop(5)
# print(list1)


Height = float(input("Enter your height in centimeters: "))
Weight = float(input("Enter your weight in kilograms: "))
Height = Height / 100
BMI = Weight / (Height * Height)
print("Your Body Mass Index is: ",BMI)
if (BMI > 0):
    if (BMI <= 16):
        print("You are severely underweight.")
    elif (BMI <= 18.5):
        print("You are underweight.")
    elif (BMI <= 25):
        print("You are healthy.")
    elif (BMI <= 30):
        print("You are overweight.")
    else:
        print("You are severely overweight.")
else:
    print("Please enter valid details.")