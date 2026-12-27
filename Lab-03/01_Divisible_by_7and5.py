#Q1 — Divisible by 7 and 5
# we used 2701 because python's range() doesn't include the ending number.
for i in range(1500, 2701):
    if i % 7 == 0 and i % 5 == 0:
        print(i)