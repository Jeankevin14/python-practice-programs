"""
Question 17: Check Positive, Negative, or Zero

Says whether a number is positive, negative or zero.

Run:  python basics/q17_positive_negative_zero.py

Example input:
    -8

Example output:
    Negative Number
"""

n = int(input())
if n > 0:
    print("Positive Number")
elif n < 0:
    print("Negative Number")
else:
    print("Zero")
