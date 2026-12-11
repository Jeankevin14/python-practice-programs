"""
Question 20: Anagram (Using sorted)

Checks whether two words are anagrams by sorting their letters.

Run:  python strings/q20_anagram_sorted.py

Example input:
    Listen
    Silent

Example output:
    Anagram
"""

s1 = input().lower()
s2 = input().lower()
if sorted(s1) == sorted(s2):
    print("Anagram")
else:
    print("Not Anagram")
