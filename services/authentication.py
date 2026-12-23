import os


class AuthenticationService:
    def __init__(self):
        # Public demonstration credentials.
        # This authentication is intended for portfolio use only.
        self.librarian_username = os.getenv(
            "LIBRARY_DEMO_USERNAME", "demo-librarian"
        )
        self.librarian_password = os.getenv(
            "LIBRARY_DEMO_PASSWORD", "demo-library"
        )

    def librarian_login(self, username, password):
        return (
            username == self.librarian_username
            and password == self.librarian_password
        )

    def reader_login(self, card_number, readers):
        for reader in readers:
            if reader.library_card_number == card_number:
                return reader
        return None
