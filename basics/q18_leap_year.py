"""
Question 18: Leap Year

Checks whether a year is a leap year.

Run:  python basics/q18_leap_year.py

Example input:
    2024

Example output:
    Leap Year
"""

year = int(input())
if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print("Leap Year")
else:
    print("Not a Leap Year")
