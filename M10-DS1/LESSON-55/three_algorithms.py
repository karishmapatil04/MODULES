# DSCM4L1 Activity 1: Three algorithms, one problem (complete program)
# How to run: python3 three_algorithms.py, or paste the whole file into one
#   Google Colab cell and press Run. No other files and no installs are needed.
# Problem: a contest has n students; student k earns k points. Total = 1 + 2 + ... + n.
# One step = one addition we count. Same answer, different number of steps.


def sum_formula(n):
    """Plan: use the formula n * (n + 1) // 2. No loop."""
    total = n * (n + 1) // 2
    steps = 1
    return total, steps


def sum_loop(n):
    """Plan: add each student's points, one student at a time."""
    total = 0
    steps = 0
    for student in range(1, n + 1):
        total = total + student
        steps = steps + 1
    return total, steps


def sum_double_loop(n):
    total = 0
    steps = 0
    for student in range(1, n + 1):
        for point in range(1, student + 1):
            total = total + 1
            steps = steps + 1
    return total, steps


n = int(input("How many students are in the contest? "))
print("Contest with n =", n, "students (student k earns k points)")
print()
total, steps = sum_formula(n)
print("Formula     : total =", total, "  steps =", steps)
total, steps = sum_loop(n)
print("Loop        : total =", total, "  steps =", steps)
total, steps = sum_double_loop(n)
print("Double loop : total =", total, "  steps =", steps)
print()
print("Same total, different number of steps.")
