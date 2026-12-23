import json
import os


class Storage:
    def __init__(self, data_directory="data"):
        if data_directory == "data":
            base = os.getenv("LOCALAPPDATA") or os.path.expanduser("~")

            data_directory = os.path.join(
                base,
                "LibraryManagementPortfolio",
                "data"
            )

        self.data_directory = data_directory
        os.makedirs(self.data_directory, exist_ok=True)

    def save(self, filename, data):
        path = os.path.join(self.data_directory, filename)

        with open(path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

    def load(self, filename):
        path = os.path.join(self.data_directory, filename)

        if not os.path.exists(path):
            return []

        try:
            with open(path, "r", encoding="utf-8") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            return []
