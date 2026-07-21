# -*- coding: utf-8 -*-
# Tumpang, Mary Grace E.
# BSIT 301
"""Lab Activity 1: Aliah's Interactive Library Kiosk"""

# Task 1: function to check if borrowing is allowed
def check_borrowing(overdue_books, status):
    if overdue_books == True:
        return "Not allowed: overdue books"
    elif status == "suspended":
        return "Not allowed: suspended account"
    else:
        return "Borrowing allowed"

# Task 5: counter for students who successfully borrowed
successful_borrowers = 0

print("=== Library Kiosk ===")
print("Type 'exit' as name to stop\n")

# Task 4: while True loop for multiple students
while True:
    # Task 2: ask for student info using input()
    name = input("Enter student name or type 'exit': ")

    if name.lower() == "exit":
        break

    # Task 6: use .lower() to handle "Yes", "YES", "Active", etc.
    overdue_input = input("Do you have overdue books? (yes/no): ")
    overdue_input = overdue_input.lower().strip()

    if overdue_input == "yes":
        overdue_books = True
    elif overdue_input == "no":
        overdue_books = False
    else:
        print("Please type 'yes' or 'no'. Try again.\n")
        continue

    status_input = input("What is your borrower status? (active/suspended): ")
    status_input = status_input.lower().strip()

    if status_input not in ["active", "suspended"]:
        print("Please type 'active' or 'suspended'. Try again.\n")
        continue

    try:
        num_books = int(input("How many books do you want to borrow? "))
    except ValueError:
        print("Please enter a number. Try again.\n")
        continue

    # Task 3: use check_borrowing() to decide message
    result = check_borrowing(overdue_books, status_input)
    print(result)

    if result == "Borrowing allowed":
        # Task 8: handle 0 books edge case
        if num_books <= 0:
            print("You didn't request any books. No books borrowed.\n")
            continue

        if num_books > 3:
            print("Warning: You can only borrow up to 3 books. Capped at 3.")
            num_books = 3

        print("You are borrowing", num_books, "book(s).")
        successful_borrowers += 1

    print()  # blank line between students

# Task 5: print total successful borrowers
print("\n=== Kiosk Session Ended ===")
print("Total students who successfully borrowed books:", successful_borrowers)
