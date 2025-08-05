# type conversion functions to directly convert one data type to another

# conversion means python interpreter automatically converts data types
# casting means you forcefully or manually converts data types

#type conversion
x = 2
y = 3.5
sum = x + y # 2.0 + 3.5 => 5.5
print(sum)


# type casting
a = "2"
b = 3.5
num = float(a) + b
print(num)

a = 3.14
a = str(a)
print(type(a))