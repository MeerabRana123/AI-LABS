#Q4 — Star Pattern
# the first for loop prints the upper half of the pattern, 
# and the second for loop prints the lower half of the pattern.

#the outer loop controls the number of rows, 
# and the inner loop controls the number of stars printed in each row.
for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()
# -1 so that the number of stars printed in each row decreases by 1
#  in the second half of the pattern.
for i in range(4, 0, -1):
    for j in range(i):
        print("*", end=" ")
    print()