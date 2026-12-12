"""
Question 21: Print Numbers in Right Triangle

Prints a right-angled triangle of counting numbers.

Run:  python patterns/q21_number_triangle.py

Example input:
    4

Example output:
    1
    1 2
    1 2 3
    1 2 3 4
"""

row = int(input())
for i in range(1, row + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()
