"""
Question 30: Reverse and Replace Only Vowels in a String

Reverses only the vowels in a string.

Run:  python strings/q30_reverse_vowels.py

Example input:
    education

Example output:
    odicatuen
"""

r = input()
s = r.lower()
vowels = []
for ch in s:
    if ch in "aeiou":
        vowels.append(ch)
vowels.reverse()
result = ""
for ch in s:
    if ch in "aeiou":
        result += vowels.pop(0)
    else:
        result += ch
print(result)
