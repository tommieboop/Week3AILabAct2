# -*- coding: utf-8 -*-
# Tumpang, Mary Grace E.
# BSIT 301
"""Lab Activity 2: Aliah's Cafeteria Queue Assistant"""

# Task 1: function to check fast lane

def check_fast_lane(minutes_left, items, teacher_pass):
    if teacher_pass:
        return "Fast lane approved"
    elif minutes_left < 10 and items <= 3:
        return "Fast lane approved"
    else:
        return "Use regular line"

# Task 2: sample data to test with

students_in_line = [
    {"name": "Marco", "minutes_left": 8, "items": 2, "teacher_pass": False},
    {"name": "Diane", "minutes_left": 15, "items": 1, "teacher_pass": False},
    {"name": "Kyle", "minutes_left": 5, "items": 6, "teacher_pass": False},
    {"name": "Ella", "minutes_left": 20, "items": 5, "teacher_pass": True},
]

# Task 3: counter for fast lane approvals
fast_lane_count = 0

# Task 2: loop through each student
for student in students_in_line:
    name = student["name"]
    minutes = student["minutes_left"]
    items = student["items"]
    has_pass = student["teacher_pass"]

    result = check_fast_lane(minutes, items, has_pass)

    print(name + ": " + result)

    if result == "Fast lane approved":
        fast_lane_count += 1
    else:
        print("  You have " + str(minutes) + " minutes left. Please use the regular line.")

# Task 3: print total at the end
print()
print("Total students approved for fast lane:", fast_lane_count)

# Task 4: Ella has 20 minutes and 5 items but teacher pass = True
# She gets approved because teacher_pass is checked first in the function

# Task 5: Explanation
print()
print("=== Explanation ===")
print("Rule-based systems need clear override conditions because not every rule carries the same weight.")
print("Take Aliah's example—if she checks time and item rules before looking at the teacher's pass, Ella gets denied even with a valid pass in hand.")
print("That's why the override check should come first.")
print("It keeps things fair and the logic easy to follow.")
print("Now, when two rules could apply at once—say the cafeteria's closed for cleaning—that closure rule needs to run before the teacher-pass check so the shutdown actually sticks.")
print("Without a clear order, the whole thing becomes a guessing game.")
print("People with legitimate exceptions end up frustrated when the system randomly blocks them.")
print("The override belongs at the top so it can shut down everything below it before wasting time.")
print("Get the sequence wrong, and a simple gate turns into a maze where the most important permissions end up evaluated last.")


def check_fast_lane_v2(minutes_left, items, teacher_pass, cafeteria_closed):
    if cafeteria_closed:
        return "Cafeteria closed for cleaning - no service"
    if teacher_pass:
        return "Fast lane approved"
    elif minutes_left < 10 and items <= 3:
        return "Fast lane approved"
    else:
        return "Use regular line"

print()
print("=== Testing with cafeteria_closed ===")