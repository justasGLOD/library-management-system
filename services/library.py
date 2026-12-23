from models.book import Book
from models.reader import Reader
from models.library_card import LibraryCard
from models.loan import Loan
from storage.storage import Storage

# =========================
# LIBRARY SERVICE
# =========================
# Main business-logic layer of the application.
# Manages books, readers, cards, loans, overdue books and saved data.
class Library:
    def __init__(self):
        # Stores the application's current data in memory.
        self.books = []
        self.readers = []
        self.cards = []
        self.loans = []
        self.removed_books = []

        # Handles reading and writing JSON data.        
        self.storage = Storage()
        self.load_data()

    # =========================
    # DATA CONVERSION
    # =========================
    # Converts model objects into dictionaries that can be stored as JSON.
    def book_to_dict(self, book):
        return {
            "title": book.title,
            "author": book.author,
            "publication_year": book.publication_year,
            "genre": book.genre,
            "quantity": book.quantity,
            "available_quantity": book.available_quantity
        }

    def reader_to_dict(self, reader):
        return {
            "reader_id": reader.reader_id,
            "name": reader.name,
            "library_card_number": reader.library_card_number
        }

    def card_to_dict(self, card):
        return {
            "card_number": card.card_number,
            "reader_id": card.reader_id
        }

    def loan_to_dict(self, loan):
        return {
            "book_title": loan.book_title,
            "reader_id": loan.reader_id,
            "borrow_date": loan.borrow_date.isoformat(),
            "due_date": loan.due_date.isoformat(),
            "return_date": loan.return_date.isoformat() if loan.return_date is not None else None
        }

    # =========================
    # SAVE DATA
    # =========================
    # Converts current objects to JSON-compatible data and saves them to files.
    def save_data(self):
        books = [self.book_to_dict(book) for book in self.books]
        readers = [self.reader_to_dict(reader) for reader in self.readers]
        cards = [self.card_to_dict(card) for card in self.cards]
        loans = [self.loan_to_dict(loan) for loan in self.loans]

        self.storage.save("books.json", books)
        self.storage.save("readers.json", readers)
        self.storage.save("cards.json", cards)
        self.storage.save("loans.json", loans)
        self.storage.save("removed_books.json", self.removed_books)

    # =========================
    # LOAD DATA
    # =========================
    # Loads previously saved JSON data and recreates the application's objects.

    def load_data(self):
        books_data = self.storage.load("books.json")

        for data in books_data:
            book = Book(
                data["title"],
                data["author"],
                data["publication_year"],
                data["genre"],
                data["quantity"]
            )

            if "available_quantity" in data:
                book.available_quantity = data["available_quantity"]

            self.books.append(book)

        readers_data = self.storage.load("readers.json")

        for data in readers_data:
            reader = Reader(data["reader_id"], data["name"])

            if data.get("library_card_number") is not None:
                reader.assign_card(data["library_card_number"])

            self.readers.append(reader)

        cards_data = self.storage.load("cards.json")

        for data in cards_data:
            self.cards.append(LibraryCard(data["card_number"], data["reader_id"]))

        loans_data = self.storage.load("loans.json")

        for data in loans_data:
            loan = Loan(data["book_title"], data["reader_id"])
            from datetime import date
            loan.borrow_date = date.fromisoformat(data["borrow_date"])
            loan.due_date = date.fromisoformat(data["due_date"])

            if data["return_date"] is not None:
                loan.return_date = date.fromisoformat(data["return_date"])

            self.loans.append(loan)

        self.removed_books = self.storage.load("removed_books.json")

    # =========================
    # BOOK MANAGEMENT
    # =========================
    # Handles adding, searching and removing books.

    def add_book(self, title, author, publication_year, genre, quantity):
        # Adds a new book or increases the quantity of an existing identical book.
        existing_book = self.get_book(title)

        if existing_book is not None:
            if (
                existing_book.author.lower() == author.lower()
                and existing_book.publication_year == publication_year
                and existing_book.genre.lower() == genre.lower()
            ):
                existing_book.quantity += quantity
                existing_book.available_quantity += quantity
                self.save_data()
                return existing_book, "Copies added to existing book."

            return None, (
                "A book with this title already exists "
                "but its information is different."
            )

        book = Book(title, author, publication_year, genre, quantity)
        self.books.append(book)
        self.save_data()

        return book, "Book added successfully."

    def get_all_books(self):
        # Returns all currently active books.
        return self.books

    def get_book(self, title):
        # Finds a book by title without case-sensitive comparison.
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def search_by_title(self, title):
        # Returns books whose titles contain the search text.
        return [book for book in self.books if title.lower() in book.title.lower()]

    def search_by_author(self, author):
        # Returns books whose authors contain the search text.
        return [book for book in self.books if author.lower() in book.author.lower()]

    def remove_book(self, title):
        # Removes a book only when all of its copies are currently available.
        book = self.get_book(title)

        if book is None:
            return False, "Book was not found."

        if book.available_quantity != book.quantity:
            return False, (
                "This book cannot be removed because "
                "some copies are currently borrowed."
            )

        self.books.remove(book)
        self.save_data()

        return True, "Book removed successfully."

    def remove_old_books(self, current_year):
        # Moves books older than 100 years to the archive.
        # Books with borrowed copies cannot be removed.
        removed_books = []
        blocked_books = []

        for book in self.books[:]:
            age = current_year - book.publication_year

            if age > 100:
                if book.available_quantity == book.quantity:
                    removed_books.append(book)
                    self.removed_books.append({
                        "title": book.title,
                        "author": book.author,
                        "publication_year": book.publication_year,
                        "genre": book.genre,
                        "quantity": book.quantity
                    })
                    self.books.remove(book)
                else:
                    blocked_books.append(book)

        self.save_data()
        return removed_books, blocked_books

    # =========================
    # READER MANAGEMENT
    # =========================
    # Handles creating readers and finding them by their reader ID.

    def register_reader(self, name):
        # Creates a new reader and assigns a unique reader ID.
        reader_id = f"READER{len(self.readers) + 1:03d}"
        reader = Reader(reader_id, name)
        self.readers.append(reader)
        self.save_data()
        return reader

    def get_reader(self, reader_id):
        # Finds a reader using their reader ID.
        for reader in self.readers:
            if reader.reader_id == reader_id:
                return reader
        return None

    # =========================
    # LIBRARY CARD MANAGEMENT
    # =========================
    # Creates cards and connects each card to a specific reader.

    def register_card(self, reader_id):
        # Creates a card, assigns it to the reader and saves the updated data.
        reader = self.get_reader(reader_id)

        if reader is None:
            return None

        card_number = f"{len(self.cards) + 1:04d}"
        card = LibraryCard(card_number, reader_id)

        self.cards.append(card)
        reader.assign_card(card_number)
        self.save_data()

        return card

    def get_reader_by_card(self, card_number):
        # Finds the reader associated with a specific library card.
        for reader in self.readers:
            if reader.library_card_number == card_number:
                return reader
        return None

    # =========================
    # LOAN MANAGEMENT
    # =========================
    # Controls borrowing and returning books.

    def reader_has_overdue_books(self, reader_id):
        # Checks whether the reader has an active overdue loan.
        for loan in self.loans:
            if (
                loan.reader_id == reader_id
                and loan.return_date is None
                and loan.is_overdue()
            ):
                return True
        return False

    def borrow_book(self, card_number, book_title):
        # Validates the reader and book before creating a new loan.
        # Readers with overdue books are prevented from borrowing.
        # A copy is removed from the available quantity when borrowed.
        reader = self.get_reader_by_card(card_number)

        if reader is None:
            return False, "Reader card was not found."

        if self.reader_has_overdue_books(reader.reader_id):
            return False, (
                "You have an overdue book. "
                "You cannot borrow another book."
            )

        book = self.get_book(book_title)

        if book is None:
            return False, "Book was not found."

        if not book.is_available():
            return False, (
                "There are no available copies "
                "of this book."
            )

        book.borrow_copy()
        loan = Loan(book.title, reader.reader_id)
        self.loans.append(loan)
        self.save_data()

        return True, loan

    def return_book(self, card_number, book_title):
        # Finds the reader's active loan, records the return date
        # and restores one available copy of the book.
        # The loan remains in history instead of being deleted.
        reader = self.get_reader_by_card(card_number)

        if reader is None:
            return False, "Reader card was not found."

        for loan in self.loans:
            if (
                loan.reader_id == reader.reader_id
                and loan.book_title.lower() == book_title.lower()
                and loan.return_date is None
            ):
                loan.return_book()
                book = self.get_book(book_title)

                if book is not None:
                    book.return_copy()

                self.save_data()
                return True, loan

        return False, "This book was not borrowed by this reader."

    # =========================
    # OVERDUE LOANS
    # =========================

    def get_overdue_loans(self):
        # Returns all active loans that are currently overdue.
        overdue_loans = []

        for loan in self.loans:
            if loan.return_date is None and loan.is_overdue():
                overdue_loans.append(loan)

        return overdue_loans
    
    # =========================
    # GENERAL BOOK SEARCH
    # =========================
    def search_books(self, query):
        # Searches books by title, author or genre using one search query.
        query = query.lower().strip()

        return [
            book for book in self.books
            if query in book.title.lower()
            or query in book.author.lower()
            or query in book.genre.lower()
        ]