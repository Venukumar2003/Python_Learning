'''

Operators 

Operators is  a specail type of symbol and performs their operands

there are different types

Arithmetic Operators
Assingnment Operators
Comparison Operators
Logical Operators
Bitwise Operators
Membership Operators
Identity Operators

'''


# Arithmetic Operators
#  It is used to perform simple math operations

# a= 10 
# b= 5
# print(a+b) 
# print (a-b)

# print(a*2)

# print(a/4)     # It gives use normal division
# print(a//4)  # Floor Divsion   # It removes decimal part
# print(a%3)   # Moulus Division  # It gives us reminder part
# print(a ** 2)  # Exponentioal  (like power)



# Assignment Operators
# It is the combination of Arithmetic operators and equal to (=)

# a = 10
# a += 4
# print(a)

# a -= 2
# print(a)

# a *= 2
# print(a)

# a /= 4
# print(a)

# a //= 4
# print(a)

# a %= 3
# print(a)

# a **= 2
# print(a)



# Comparison Operators
# It is used to compare two values

# a = 10
# b = 30
# c = 10

# d = a

# print(a == c)

# print(a < 10)

# print(a > 10)

# print(a <= 3)

# print(a >= 3)

# print(a != 4)


# Logical Operators
# It is used to combine two  or more conditions

# and   # all conditions must be true then only it returns true otherwise it returns false

# or    # if any one condition is true it returns true otherwise it returns false

# not    # it is used reverse the condition
        #  Intentionally setting condition not true

a = 10
b = 30
c = 50
d = c

# if a > 4 and b == 30 :
#     print("It is true")
# else:
#     print("It is not true")


# if a > 4 or b == 100 :
#     print("It is true")
# else:
#     print("It is not true")


# if not a > 4  :
#     print("It is true")
# else:
#     print("It is not true")


# Membership Operators
# It checks the value is exist or not 

# in 
# not in


# a= [20,30,"Venu","Bhargava"]

# print("Venu" in a)

# print(50 in a)

# print(50 not in a)

# print("Venu" not in a)


# Identity Operators
#  It checks and compare the references of two or more values and variables

# is
# is not

#  differences
#  ==  -----> It checks and compare values only
#  is -----> It checks and compares their references also

# fruits = ["apple","banana","orange"]

# a =  ["apple","banana","orange"]

# b= 30

# c=b


# print(a is fruits)
# print(fruits is a)

# print(a == fruits)
# print(fruits == a)

# print( b is c)
# print(b == c)


# print(fruits is not a)

# print( b is not c)


# BitWise Operators
# It is used to calculate the binary bits
# Basically developer wont use this bitwise operators 

'''
& ------ Bitwise AND Operator


Truth table of Bitwise AND

A    B     A&B
0    0      0
0    1      0
1    0      0
1    1      1


| ------- Bitwise OR operator

Truth table of Bitwise OR

A    B     A&B
0    0      0
0    1      1
1    0      1
1    1      1


^ ------ Bitwise XOR operator


Truth table of Bitwise XOR

A    B     A&B
0    0      1
0    1      0
1    0      0
1    1      1


~ ------ bitwise NOT Operator 

It will give use negative values   

<< ------ Left Shift
>> ------ right Shift

'''

a = 5
b = 4

print(a & b)