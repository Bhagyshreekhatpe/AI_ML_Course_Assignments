#Q8. Find the Factorial of a Number
#Write a Python program to calculate the factorial of a given number using a loop.

num = int(input("Enter a number: "))
factorial = 1
for i in range(1, num + 1):
    factorial = factorial * i

print("Factorial:", factorial)