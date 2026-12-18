from models import LibraryItem, Book, Magazine, DVD, Member


def main():
    book = Book("Python 101", 1, "A. Rao")
    magazine = Magazine("Tech Today", 2, 42)
    dvd = DVD("OOP in Action", 3, 90)

    alice = Member("Alice", 101)
    bob = Member("Bob", 102, max_items=1)

    print("=== a. Abstract class check ===")
    try:
        item = LibraryItem("x", 1)
    except TypeError as e:
        print(f"TypeError: {e}")

    print("\n=== b. Borrowing and already-borrowed error ===")
    alice.borrow(book)
    print(f"Alice borrowed: {alice.borrowed_titles()}")
    try:
        bob.borrow(book)
    except ValueError as e:
        print(f"ValueError: {e}")

    print("\n=== c. Borrow-limit error ===")
    bob.borrow(magazine)
    print(f"Bob borrowed: {bob.borrowed_titles()}")
    try:
        bob.borrow(dvd)
    except ValueError as e:
        print(f"ValueError: {e}")

    print("\n=== d. Not-borrowed error ===")
    try:
        alice.return_item(dvd)
    except ValueError as e:
        print(f"ValueError: {e}")

    print("\n=== e. Successful return with late fee ===")
    fee = alice.return_item(book, days_late=3)
    print(f"Alice returned '{book.title}' 3 days late. Late fee: Rs {fee}")
    print(f"Alice borrowed: {alice.borrowed_titles()}")

    print("\n=== f. Polymorphism loop ===")
    items = [book, magazine, dvd]
    for item in items:
        print(item.describe())
        print(f"  Late fee for 3 days: Rs {item.late_fee(3)}")

    print("\n=== g. Encapsulation proof ===")
    try:
        print(book.__available)
    except AttributeError as e:
        print(f"AttributeError: {e}")
    print(f"book.is_available(): {book.is_available()}")

    print("\n=== h. Class attribute check ===")
    print(f"LibraryItem.total_items = {LibraryItem.total_items}")
    print(f"Book.total_items = {Book.total_items}")


if __name__ == "__main__":
    main()
