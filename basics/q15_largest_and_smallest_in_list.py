"""
Question 15: Largest and Smallest Number in a List

Prints the largest and smallest number in a list.

Run:  python basics/q15_largest_and_smallest_in_list.py

Example input:
    4 19 -3 7

Example output:
    largest = 19
    smallest = -3
"""

num = list(map(int, input().split()))
print("largest =", max(num))
print("smallest =", min(num))
