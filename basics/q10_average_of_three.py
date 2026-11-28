"""
Question 10: Average of 3 Numbers

Reads three numbers on one line and prints their average.

Run:  python basics/q10_average_of_three.py

Example input:
    4 8 9

Example output:
    7.0
"""

a, b, c = map(int, input().split())
avg = (a + b + c) / 3
print(avg)
