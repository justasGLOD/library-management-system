import tkinter as tk

from ui.app import LibraryApp

# =========================
# APPLICATION ENTRY POINT
# =========================
# Creates the main Tkinter window and starts the library application.
root = tk.Tk()
# Initializes the main application and its user interface.
app = LibraryApp(root)
# Keeps the application running and responsive to user actions.
root.mainloop()