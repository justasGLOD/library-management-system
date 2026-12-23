from datetime import date, timedelta


# =========================
# LOAN MODEL
# =========================
# Represents one book borrowing transaction.
# Stores the book, reader, borrowing date, due date and return date.
class Loan:
    def __init__(self, book_title, reader_id, borrow_date=None, loan_days=14):
        self.book_title = book_title
        self.reader_id = reader_id

        # Uses the provided date or today's date for new loans.
        self.borrow_date = borrow_date or date.today()

        # Calculates the due date from the borrowing date and loan period.
        self.due_date = self.borrow_date + timedelta(days=loan_days)

        # None means the book has not been returned yet.
        self.return_date = None

    # Checks whether the loan is overdue.
    def is_overdue(self):
        if self.return_date is not None:
            # For returned books, checks whether they were returned late.
            return self.return_date > self.due_date

        # For active loans, compares the current date with the due date.
        return date.today() > self.due_date

    # Marks the loan as returned by recording today's date.
    def return_book(self):
        if self.return_date is None:
            self.return_date = date.today()
            return True

        # Prevents returning the same loan more than once.
        return False