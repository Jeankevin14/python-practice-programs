"""
Question 29: Longest Substring Without Repeating Character

Finds the length of the longest substring with no repeated characters.

Run:  python strings/q29_longest_unique_substring.py

Example input:
    abcabcbb

Example output:
    3
"""

s = input()
mlen = 0
for i in range(len(s)):
    sub = ""
    for j in range(i, len(s)):
        if s[j] not in sub:
            sub += s[j]
            mlen = max(mlen, len(sub))
        else:
            break
print(mlen)
