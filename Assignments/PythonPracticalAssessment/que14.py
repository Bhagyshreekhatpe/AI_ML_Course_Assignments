#Q14. Check Armstrong Number
#Write a Python program to check whether a given number is an Armstrong number. An Armstrong number is equal
#to the sum of its digits, each raised to the power of the number of digits.

num = int(input("Enter a number: "))
original = num
total = 0
digits = len(str(num))

while num > 0:
    digit = num % 10
    total = total + digit ** digits
    num = num // 10

if original == total:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")