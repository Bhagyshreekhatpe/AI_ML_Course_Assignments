# Q3. Swap Two Numbers
# Write a Python program to swap the values of two numbers. First solve it using a third variable, and then solve it
# without using a third variable.

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Swapping the value using third variable:
print("Before swapping:")
print("a =", a)
print("b =", b)

temp = a
a = b
b = temp

print("After swapping:")
print("a =", a)
print("b =", b)

# Swapping the value without using third variable:
a, b = b, a

print("After swapping without third variable:")
print("a =", a)
print("b =", b)