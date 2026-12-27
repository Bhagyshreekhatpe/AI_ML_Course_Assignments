# Q20. Find the Frequency of Each Element in a List
# Write a Python program to count how many times each element appears in a list

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))

checked = []

for num in numbers:
    if num not in checked:
        count = numbers.count(num)
        print(num, "appears", count, "times")
        checked.append(num)