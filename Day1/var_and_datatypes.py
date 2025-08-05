""" 

Rules for Naming Python Identifiers
It cannot be a reserved python keyword.
It should not contain white space.
It can be a combination of A-Z, a-z, 0-9, or underscore.
It should start with an alphabet character or an underscore ( _ ).
It should not contain any special character other than an underscore ( _ ).

Examples of Python Identifiers:
Valid identifiers:
var1
_var1
_1_var
var_1

Invalid Identifiers
!var1
1var
1_var
var#1
var 1

"""

# variable = value
# variable's value can be changed

name = "Piyush"
age = 22
price = 10.5
check = True
a = None

age2 = age

print(name)

print("My name is", name)
print("My age is", age2)


# Data types
print(type(name))
print(type(age))
print(type(price))
print(type(check))
print(type(a))