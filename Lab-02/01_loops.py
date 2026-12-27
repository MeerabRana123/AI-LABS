
# 1. While Loop

count = 0

while count < 3:
    count = count + 1
    print("Hello Geek")


# 2. Single Statement While Loop

count = 0

while count == 0:
    print("Hello Geek")
    count = count + 1


# 3. For Loop — List Iteration

print("\nList Iteration")

l = ["geeks", "for", "geeks"]

for i in l:
    print(i)


# 4. For Loop — Tuple Iteration

print("\nTuple Iteration")

t = ("geeks", "for", "geeks")

for i in t:
    print(i)


# 5. For Loop — String Iteration

print("\nString Iteration")

s = "Geeks"

for i in s:
    print(i)


# 6. Iterating by Index

print("\nIterating by Index")

my_list = ["geeks", "for", "geeks"]

for index in range(len(my_list)):
    print(my_list[index])


# 7. Continue Statement

print("\nContinue Statement")

for letter in "geeksforgeeks":
    if letter == "e" or letter == "s":
        continue

    print("Current Letter:", letter)


# 8. Break Statement

print("\nBreak Statement")

for letter in "geeksforgeeks":
    if letter == "e" or letter == "s":
        break

    print("Current Letter:", letter)
