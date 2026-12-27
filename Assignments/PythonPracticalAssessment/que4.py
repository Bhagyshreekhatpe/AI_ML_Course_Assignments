#Q4. Check Even or Odd
#Write a Python program to accept a number from the user and check whether it is even or odd.

num=int(input("Enter a number:"))
if num % 2 == 0:
    print(num, "is an Even number")
else:
    print(num, "is an Odd number")