import tkinter as tk
from tkinter import messagebox

from services.authentication import AuthenticationService

# Creates the authentication service used to validate librarian credentials.
auth_service = AuthenticationService()

# =========================
# LIBRARIAN LOGIN WINDOW
# =========================
# Opens a separate login window where the librarian enters their credentials.
def show_librarian_login(root):
    # Configure the login window size and prevent manual resizing.
    login_window = tk.Toplevel(root)
    login_window.title("Bibliotekininko prisijungimas")
    login_window.geometry("500x400")
    login_window.resizable(False, False)

    tk.Label(
        login_window,
        text="BIBLIOTEKININKO PRISIJUNGIMAS",
        font=("Arial", 22, "bold")
    ).pack(pady=40)
    # Username input field.
    tk.Label(login_window, text="Vartotojo vardas:", font=("Arial", 14)).pack(pady=(10, 5))

    username_entry = tk.Entry(login_window, font=("Arial", 14), width=30)
    username_entry.pack()
    # Password input field. Characters are hidden using "*".
    tk.Label(login_window, text="Slaptažodis:", font=("Arial", 14)).pack(pady=(20, 5))

    password_entry = tk.Entry(login_window, font=("Arial", 14), width=30, show="*")
    password_entry.pack()
    # =========================
    # LOGIN VALIDATION
    # =========================
    # Reads the entered credentials and checks them using AuthenticationService.
    def login():
        username = username_entry.get()
        password = password_entry.get()

        if auth_service.librarian_login(username, password):
            messagebox.showinfo("Prisijungimas", "Prisijungimas sėkmingas!")
            login_window.destroy()
        else:
            messagebox.showerror("Klaida", "Neteisingas vartotojo vardas arba slaptažodis.")
    # Starts the login process.
    tk.Button(login_window, text="Prisijungti", font=("Arial", 14), width=20, command=login).pack(pady=30)
    # Closes the login window without logging in.
    tk.Button(login_window, text="Atšaukti", font=("Arial", 12), command=login_window.destroy).pack()