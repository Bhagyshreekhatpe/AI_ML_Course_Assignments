# Q18. Remove Duplicate Elements from a List
# Write a Python program to remove duplicate elements from a list without changing the original order.

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

unique_numbers = []

for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print("List after removing duplicates:", unique_numbers)