# hello world
print("Hello, world!")
# This is a simple Python script that prints "Hello, world!" to the console.

# variables
greeting = "Hello, world!"
print(greeting)

# print + concatenation
name = "Alice"
print(greeting + " My name is " + name + ".")

# print with format
print(f"{greeting} My name is {name}.")

# Exist diferents ways to print in Python:
# 1. Using the print function
# 2. Using formatted strings (f-strings)
# 3. Using string concatenation
# 4. Using the format method
# 5. Using the % operator for formatting

# reserved words
# Python has a set of reserved words that cannot be used as variable names.
# These include keywords like `if`, `else`, `while`, `for`, `def`, `class`, etc.
# You can find the complete list of reserved words in the Python documentation.

# Operators mathematical

# Python supports various mathematical operators:
# 1. Addition: +
num1 = 5
num2 = 3
result_add = num1 + num2
print(f"Addition: {num1} + {num2} = {result_add}")

# 2. Subtraction: -
result_sub = num1 - num2
print(f"Subtraction: {num1} - {num2} = {result_sub}")

# 3. Multiplication: *
result_mul = num1 * num2
print(f"Multiplication: {num1} * {num2} = {result_mul}")

# 4. Division: /
result_div = num1 / num2
print(f"Division: {num1} / {num2} = {result_div}")

# 5. Modulus: %
result_mod = num1 % num2
print(f"Modulus: {num1} % {num2} = {result_mod}")

# 6. Exponentiation: **
result_exp = num1 ** num2
print(f"Exponentiation: {num1} ** {num2} = {result_exp}")

# 7. Floor Division: //
result_floor_div = num1 // num2
print(f"Floor Division: {num1} // {num2} = {result_floor_div}")

# 8. Unary Negation: -
result_neg = -num1
print(f"Unary Negation: -{num1} = {result_neg}")

# 9. Unary Positive: +
result_pos = +num1
print(f"Unary Positive: +{num1} = {result_pos}")

# 10. Bitwise AND: &
bitwise_and = num1 & num2
print(f"Bitwise AND: {num1} & {num2} = {bitwise_and}")

# 11. Bitwise OR: |
bitwise_or = num1 | num2
print(f"Bitwise OR: {num1} | {num2} = {bitwise_or}")

# 12. Bitwise XOR: ^
bitwise_xor = num1 ^ num2
print(f"Bitwise XOR: {num1} ^ {num2} = {bitwise_xor}") # XOR is exclusive OR, it returns 1 if the bits are different, otherwise 0.

# 13. Bitwise NOT: ~
bitwise_not = ~num1
print(f"Bitwise NOT: ~{num1} = {bitwise_not}") # Bitwise NOT inverts the bits of the number.

# 14. Left Shift: <<
left_shift = num1 << 1
print(f"Left Shift: {num1} << 1 = {left_shift}") # Left shift shifts the bits of the number to the left, effectively multiplying it by 2 for each shift.

# 15. Right Shift: >>
right_shift = num1 >> 1
print(f"Right Shift: {num1} >> 1 = {right_shift}") # Right shift shifts the bits of the number to the right, effectively dividing it by 2 for each shift.

# 16. Identity Operators: is, is not
a = [1, 2, 3]
b = a
c = a[:]
print(f"a is b: {a is b}")  # True, because b is a reference to a
print(f"a is c: {a is c}")  # False, because c is a copy of a
print(f"a is not c: {a is not c}")

# 17. Membership Operators: in, not in
my_list = [1, 2, 3, 4, 5]
print(f"2 in my_list: {2 in my_list}")  # True, because 2 is an element of my_list
print(f"6 not in my_list: {6 not in my_list}")  # True, because 6 is not an element of my_list  








