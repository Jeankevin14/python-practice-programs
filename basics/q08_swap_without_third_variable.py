"""
Question 8: Swap Two Variables Without Third Variable

Swaps two values with arithmetic, then with tuple unpacking.

Run:  python basics/q08_swap_without_third_variable.py

Example output:
    a = 20
    b = 10
    a = 20
    b = 10
"""

# Method 1: Using arithmetic
a = 10
b = 20
a = a + b
b = a - b
a = a - b
print("a =", a)
print("b =", b)

# Method 2: Pythonic
a = 10
b = 20
a, b = b, a
print("a =", a)
print("b =", b)
