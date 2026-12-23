# =========================
# BOOK MODEL
# =========================
# Represents a book and tracks its total and currently available copies.
class Book:
    def __init__(self, title, author, publication_year, genre, quantity):
        self.title = title
        self.author = author
        self.publication_year = publication_year
        self.genre = genre

        # Total number of copies owned by the library.
        self.quantity = quantity

        # Number of copies currently available for borrowing.
        self.available_quantity = quantity

    # Checks whether at least one copy is available.
    def is_available(self):
        return self.available_quantity > 0

    # Decreases the available copy count when a book is borrowed.
    def borrow_copy(self):
        if self.is_available():
            self.available_quantity -= 1
            return True

        return False

    # Increases the available copy count when a book is returned.
    def return_copy(self):
        if self.available_quantity < self.quantity:
            self.available_quantity += 1
            return True

        return False