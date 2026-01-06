a = 10
b = 0
try :
    c = a/b
except ZeroDivisionError:
    print("The error Zero by division occurs")


# Errors : Serious problems in the program logic that cannot be handled. Examples include syntax errors or memory errors.
# Exception : Less severe problems that occur at runtime

# n = 10
# a = n/0 might throws an exception to handle

# syntax and usage

try :
    n = 0
    exp =  500 / n
except ZeroDivisionError :
    print("\n Enter the number greater then 0 \n")
except ValueError :
    print("enter a valid number !")
else:
    print(exp)
finally :
    print("Executed  successfully completed")

# arithmetic error
try:
    raise ArithmeticError("Arithmetic error occurred")
except ArithmeticError as e:
    print(e)


# index error
my_list = [1, 2, 3]

try:
    element = my_list[5]
except IndexError as e:
    print(e)

# key error
d = {"key1": "value1"}

try:
    val = d["key2"]
except KeyError as e:
    print(e)

