# Q15. Find the Largest and Second-Largest Element in a List
#Write a Python program to find the largest and second-largest distinct numbers in a list without using the sort()
# function

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

largest = numbers[0]
second_largest = None

for num in numbers:
    if num > largest:
        second_largest = largest
        largest = num
    elif num != largest:
        if second_largest is None or num > second_largest:
            second_largest = num

print("Largest number:", largest)
print("Second largest number:", second_largest)