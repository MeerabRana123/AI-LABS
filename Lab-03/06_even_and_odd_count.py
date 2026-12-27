numbers = (1, 2, 3, 4, 5, 6, 7, 8, 9)

even = 0 # bcz we are counting the number of even numbers, we initialize the variable even to 0.
odd = 0 # bcz we are counting the number of odd numbers, we initialize the variable odd to 0.

for i in numbers:
    if i % 2 == 0:
        even += 1
    else:
        odd += 1

print("Number of even numbers:", even)
print("Number of odd numbers:", odd)