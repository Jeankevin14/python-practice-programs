"""
Question 13b: Right Triangle Star Pattern

Prints a right-angled triangle of stars.

Run:  python patterns/q13b_right_triangle_stars.py

Example input:
    4

Example output:
    *
    * *
    * * *
    * * * *
"""

row = int(input())
for i in range(1, row + 1):
    for j in range(i):
        print("*", end=" ")
    print()
