"""
Question 2: Palindrome Check

Checks whether a word reads the same forwards and backwards.

Run:  python strings/q02_palindrome_check.py

Example input:
    madam

Example output:
    Palindrome
"""

n = input()
if n[::-1] == n:
    print("Palindrome")
else:
    print("Not a palindrome")
