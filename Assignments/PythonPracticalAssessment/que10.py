# Q10. Generate the Fibonacci Series
# Write a Python program to generate the Fibonacci series up to N terms

n = int(input("Enter the number of terms: "))

a = 0
b = 1

for i in range(n):
    print(a, end=" ")
    a, b = b, a + b