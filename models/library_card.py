# =========================
# LIBRARY CARD MODEL
# =========================
# Represents a library card and links it to a specific reader.
class LibraryCard:
    def __init__(self, card_number, reader_id):
        self.card_number = card_number
        self.reader_id = reader_id