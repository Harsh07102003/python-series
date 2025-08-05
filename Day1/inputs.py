# input() statement is used to accept values (using keyword) from user

# input()   # result for input() is always a str
# int(input())  # int
# float(input()) # # float


# name = input("enter name:")
# print(name)


val = int(input("enter value:"))
print(type(val), val)


# example
name = input("enter name:")
age = int(input("enter age:"))
grade = float(input("enter grade:"))
print("Hi", name)
print("Youe age is:", age)
print("Your marks is:", grade)