#Q9 — Fibonacci Series
# the next number in the Fibonacci series is found by adding up the two numbers before it.
a = 0
b = 1

while a <= 50:
    print(a, end=" ")
    a, b = b, a + b