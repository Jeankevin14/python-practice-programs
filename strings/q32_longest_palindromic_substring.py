"""
Question 32: Largest Palindromic Substring

Finds the longest palindrome inside a string.

Run:  python strings/q32_longest_palindromic_substring.py

Example input:
    forgeeksskeegfor

Example output:
    geeksskeeg
"""

s = input()
largest = ""
for i in range(len(s)):
    for j in range(i + 1, len(s) + 1):
        sub = s[i:j]
        if sub == sub[::-1] and len(sub) > len(largest):
            largest = sub
print(largest)
