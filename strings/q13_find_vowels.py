"""
Question 13: Find Vowels in a String

Prints every vowel in a string and how many there are.

Run:  python strings/q13_find_vowels.py

Example input:
    Programming

Example output:
    o
    a
    i
    count = 3
"""

s = input()
count = 0
for ch in s:
    if ch in "aeiouAEIOU":
        print(ch)
        count += 1
print("count =", count)
