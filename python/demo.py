# demo.py
from operation import *

print("==== Library Management System Demo ====\n")

print(add_book("001", "Python Basics", "John Doe", "Fiction", 2))
print(add_book("002", "Data Science 101", "Jane Smith", "Non-Fiction", 1))

print(add_member("M001", "Alice", "alice@mail.com"))
print(add_member("M002", "Bob", "bob@mail.com"))

print("\n--- Search Results ---")
for result in search_books("python"):
    print(result)

print("\n--- Borrowing Book ---")
print(borrow_book("M001", "001"))
print(borrow_book("M001", "002"))
print(borrow_book("M001", "003"))  # Invalid ISBN

print("\n--- Returning Book ---")
print(return_book("M001", "001"))

print("\n--- Deleting Member ---")
print(delete_member("M002"))