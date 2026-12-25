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

# love = "SUBHASHREE"
# print("I love her so much!💘💘💕😭😭", love)

# import random

# her_name = "Subhashree"

# encounters = [
#     "You saw her in the canteen!👀",
#     "She smiled!",
#     "She waved BYE!",
#     "You forgot how to react!😭",
#     "You walked away 😂"]
# print("Today's Canteen Report ❤️")
# print("-------------------------")

# print(random.choice(encounters))

# import random

# her_name = "Subhashree"

# encounters = [
#     "You saw her in the canteen 👀",
#     "She smiled 😊",
#     "She waved BYE! 👋",
#     "You said HELLO! 😎",
#     "You got nervous 😂"]

# print("\n💗 CANTEEN ENCOUNTER REPORT 💗")
# print("--------------------------------")

# for day in range(1, 4):
#     event = random.choice(encounters)
#     print(f"Day {day}: {event}")

# print("--------------------------------")
# print("Report completed! 🐍")


import random

her_name = "Subhashree"

situations = [
    "She smiled",
    "She waved",
    "You crossed paths",
    "She said hello",
    "Nothing happened"
]

situation = random.choice(situations)

print("\n💗 SUBHASHREE ENCOUNTER 💗")
print("Situation:", situation)
print("----------------------------")

if situation == "She smiled":
    print("Give a friendly smile back! 😊")

elif situation == "She waved":
    print("Wave back! 👋")

elif situation == "You crossed paths":
    print("Stay natural and say hello if appropriate! 😎")

elif situation == "She said hello":
    print("Reply with a cheerful HELLO! 😁")

else:
    print("No worries! Enjoy your day. 🐍")

print("----------------------------")
print("Program completed!")
