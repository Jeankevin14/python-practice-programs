"""
Question 36: Simple Program Using pass

Shows that pass does nothing inside a loop.

Run:  python basics/q36_pass_statement.py

Example output:
    1
    2
    3
    4
    5
"""

for i in range(1, 6):
    if i == 3:
        pass
    print(i)
