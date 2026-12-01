"""
Question 16: Calculator (All Operators)

A calculator for +, -, *, /, % and //.

Run:  python basics/q16_calculator.py

Example input:
    15
    //
    4

Example output:
    Ans = 3
"""

a = int(input())
op = input()
b = int(input())
if op == "+":
    print("Ans =", a + b)
elif op == "-":
    print("Ans =", a - b)
elif op == "*":
    print("Ans =", a * b)
elif op == "/":
    print("Ans =", a / b)
elif op == "%":
    print("Ans =", a % b)
elif op == "//":
    print("Ans =", a // b)
else:
    print("Invalid operator")
