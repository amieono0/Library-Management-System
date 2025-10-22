from operation  import *

def run_tests():
    books = {}
    members = []
    genres = ("Fiction", "Non-Fiction")

    # Test adding a book
    assert add_book(books, "111", "Book A", "Author A", "Fiction", 3, genres) == "Book added successfully."

    # Test adding member
    assert add_member(members, "M001", "Isatu", "isatu@mail.com") == "Member added successfully."

    # Test borrowing book
    assert borrow_book(books, members, "M001", "111") == "Book borrowed successfully."

    # Test returning book
    assert return_book(books, members, "M001", "111") == "Book returned successfully."

    # Test deleting book
    assert delete_book(books, "111") == "Book deleted successfully."

    print(" All tests passed!")

if __name__ == "_main_":
    run_tests()