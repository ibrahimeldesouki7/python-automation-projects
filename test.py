print("200 is a great number")

import os
print(os.name)

import logging
logger=logging.getLogger("MAIN")
logger.error("Error happened in the app")


numbers=list(range(5, 30, 10))
print(numbers)

names=["ben", "sally", "amy", "george", "randy", "alice"]
x=len(names)
y=names.__len__()
print(x)
print(y)

n=names.index("george")
print(n)
for index in range(0, len(names)):
    print(names[index], 'is found at index:', index)


ages={"ben": 35, "joe": 37, "sally": 22, "jeff": 18}
print(ages)
print(ages.keys())
for age in ages:
    print(age)

num=17
for test in range(2, num):
    if num%test==0 and num!=test:
        print(num, 'equals', test, '*', num//test)
        print(num, 'is not a prime number')
        break
    else:
        print(num, 'is a prime number!')
        break


# a,b=0,1
# print(a, b)
#
# ages={"ben": 35, "joe": 37, "sally": 22, "jeff": 18, "alex": 99}
# remKey=input("please enter a key to remove:")
# del ages[remKey]
# print(ages)


# def print_fib(n):
#     a,b=0,1
#     while b<n:
#         print(b)
#         a,b=b,a+b
# def calc_fib(n):
#     result=[]
#     a,b=0,1
#     while b<n:
#         result.append(b)
#         a,b=b,a+b
#     return result
# print_fib(23)
# print(calc_fib(23))
#
# while True:
#     try:
#         print("let us solve the equation (x/2)/(x-y)")
#         print("please enter 0 to exit")
#         x=float(input("please enter a value of x:"))
#         y=float(input("please enter a value of y:"))
#         if x==0 or y==0:
#             break
#         z=(x/2)/(x-y)
#     except ZeroDivisionError as e:
#         print("There was an error in the code")
#         print("you entered a value that caused a division by Zero")
#     except NameError as e:
#         print("There was an error in the code")
#         print("you entered a text value where a number was expected")
#     except Exception as e:
#         print("There was an error in the code")
#         print("Error msg:", str(e))
#     except TypeError() as e:
#         print("There was a wrong data type in the code")
#
#
#     else:
#         print("solving (x/2)/(x-y) for values x=", x, "and y=", y, "we get the result:", z)
#
#     finally:
#         print("clean up code goes here!")



# import math, random
# class Circle:
#     def __init__(self):
#         self.radius=random.uniform(1.1, 9.5)
#     def calc_circumference(self):
#         return math.pi*2*self.radius
#     def calcdiameter(self):
#         return self.radius*2
#     def calcarea(self):
#         return math.pi*(self.radius*2)
# circles=[]
# for i in range(0, 10):
#     c=Circle()
#     circles.append(c)
# for c in circles:
#     print("radius:", c.radius, "circumference:", c.calc_circumference(), "diameter:", c.calcdiameter(), "area:", c.calcarea())



import math
# class Shape:
#     def __init__(self):
#         self.color="Red"
#         self.sides=0
# class Square(Shape):
#     def __init__(self, w, c):
#         Shape.__init__(self)
#         self.width=w
#         self.color=c
# sq1=Square(5, "Blue")
# print(sq1.width, sq1.color)


class Shape():
    def __init__(self):
        self.color="Red"
        self.sides=0
    def calcarea(self):
        return 0
class Quadrilateral(Shape):
    def __init__(self, w, l, c):
        Shape.__init__(self)
        self.sides=4
        self.width=w
        self.length=l
        self.color=c
    def calcarea(self):
        return self.width * self.length
class Square(Quadrilateral):
    def __init__(self, w, c):
        super(Square, self).__init__(w, w, c)
        self.sides=4
    def sq_sizes(self):
        print(f"square sizes: {sq1.width} * {sq1.sides} {sq1.color}, {sq2.width} * {sq2.sides} {sq2.color}")
    def calcarea(self):
        return self.width ** 2
class Circle(Shape):
    def __init__(self, r, c):
        super(Circle, self).__init__()
        self.radius=r
        self.color=c
        self.sides=0
    def cir(self):
        print(f"circle: {self.radius} {self.color}")
    def calcarea(self):
        return math.pi * (self.radius ** 2)

sq1=Square(5, "blue")
sq2=Square(9, "green")
c=Circle(10, "orange")
squ_area=sq1.calcarea()
sq1.sq_sizes()
c.cir()
print(squ_area)




























