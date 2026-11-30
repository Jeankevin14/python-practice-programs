"""
Question 12: Fahrenheit to Celsius Conversion

Converts a Fahrenheit temperature to Celsius.

Run:  python basics/q12_fahrenheit_to_celsius.py

Example input:
    98

Example output:
    36.66666666666667
"""

f = int(input())
c = (f - 32) * (5 / 9)
print(c)
