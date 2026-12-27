#Q19. Count Vowels and Consonants in a String
#Write a Python program to count the number of vowels and consonants in a given string. Ignore spaces and count
#alphabetic characters only.

text = input("Enter a string: ")

vowels = 0
consonants = 0

for char in text:
    if char.isalpha():
        if char.lower() in "aeiou":
            vowels = vowels + 1
        else:
            consonants = consonants + 1

print("Number of vowels:", vowels)
print("Number of consonants:", consonants)