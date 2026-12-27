#Q10 — 2D Array

m = int(input("Enter rows: ")) # m means the number of rows in the 2D array, which we get from the user input.
n = int(input("Enter columns: ")) # n means the number of columns in the 2D array, which we get from the user input.    

array = [] # we start with an empty list to hold the rows of the 2D array.
# we are going to build the table one row at a time, so we will use a loop to create each row and add it to the array.
for i in range(m):
    row = []

    for j in range(n):
        row.append(i * j)

    array.append(row)

print(array)