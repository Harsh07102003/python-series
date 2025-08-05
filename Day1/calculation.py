# types of operators
"""
Arithmetic operators: + , - , * , / , % , **
Relational/comparison operators: == , != , > , < , >= , <=
Assignment operators: = , += , -= , *= , /= , %= , %%=
Logical Operators: not , and , or
"""


# here 'a' and 'b' is operands.
# '+', '-', '*', '/' is operators.

# Arithmetic operator
a = 10
b = 4
print(a + b)
print(a % b) # remainder
print(a ** b) # a^b

"""
a = 10
b = 5
mul = a * b
print(mul)
"""


# Relational operator
x = 50
y = 20

print(x == y) # False
# print(x != y) # True
# print(x >= y) # True
# print(x > y) # True
# print(x <= y) # False
# print(x < y) # False


# Assignment operators
num = 20
#num = num + 10 # 20+10 => 30
num += 10
print("num:",num)


# Logical operators
p = 50
q = 20
print(not False)
print(not (p > q))

val1 = True
val2 = True
print("AND operator:", val1 and val2)

# val1 = True
# val2 = False
# print(val1 and val2) # this will return False becuase of no any same value

v1 = True
v2 = False
print("OR operator:", val1 or val2)

# v1 = 10
# v2 = 5
# print("OR operator:", (v1 == v2) or (v1 > v2)) # this will return true

# v1 = False
# v2 = False
# print("or operator:",val1 or val2) # this will return False