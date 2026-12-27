#Q17. Check Whether a String is a Palindrome
#Write a program to check whether a given string is a palindrome

text = input("Enter a string: ")

reverse = text[::-1]

if text == reverse:
    print("Palindrome String")
else:
    print("Not a Palindrome String")