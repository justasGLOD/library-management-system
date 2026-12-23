# =========================
# READER MODEL
# =========================
# Represents a library reader and stores their ID, name and card number.
class Reader:
    def __init__(self, reader_id, name):
        self.reader_id = reader_id
        self.name = name
        self.library_card_number = None

    # Assigns a library card number to this reader.
    def assign_card(self, card_number):
        self.library_card_number = card_number

    # Checks whether the reader currently has a library card.
    def has_card(self):
        return self.library_card_number is not None