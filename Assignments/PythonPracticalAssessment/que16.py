# Q16. Reverse a String
#Write a Python program to reverse a given string. Then solve it again without using slicing ([::-1])

text = input("Enter a string: ")

reverse = text[::-1]

print("Reversed string:", reverse)

reverse = ""

for char in text:
    reverse = char + reverse

print("Reversed string without slicing:", reverse)