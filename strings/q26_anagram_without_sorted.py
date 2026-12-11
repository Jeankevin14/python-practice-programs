"""
Question 26: Anagram Without sorted()

Checks for anagrams by comparing letter counts.

Run:  python strings/q26_anagram_without_sorted.py

Example input:
    night
    thing

Example output:
    Anagram
"""

s1 = input()
s2 = input()
if len(s1) == len(s2) and all(s1.count(i) == s2.count(i) for i in s1):
    print("Anagram")
else:
    print("Not Anagram")
