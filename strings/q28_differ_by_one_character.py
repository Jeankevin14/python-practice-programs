"""
Question 28: Check if Two Strings Differ by Exactly One Character

Checks whether two strings differ in exactly one position.

Run:  python strings/q28_differ_by_one_character.py

Example input:
    cat
    cut

Example output:
    Yes
"""

s1 = input()
s2 = input()
count = 0
if len(s1) == len(s2):
    for i in range(len(s1)):
        if s1[i] != s2[i]:
            count += 1
if count == 1:
    print("Yes")
else:
    print("No")
