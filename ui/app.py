import tkinter as tk
from tkinter import messagebox, ttk

from services.authentication import AuthenticationService
from services.library import Library

class LibraryApp:
    # =========================
    # APPLICATION INITIALIZATION
    # =========================
    def __init__(self, root):
        self.root = root
        self.root.title("Bibliotekos sistema")
        self.root.attributes("-fullscreen", True)
        self.root.bind("<Escape>", lambda event: self.root.attributes("-fullscreen", False))
        self.authentication = AuthenticationService()
        self.library = Library()
        self.setup_style()
        self.show_main_screen()
    # =========================
    # UI STYLE AND THEME
    # =========================
    def setup_style(self):
        style = ttk.Style()
        style.theme_use("clam")

        background = "#0F172A"
        surface = "#1E293B"
        surface_hover = "#273449"
        primary = "#3B82F6"
        primary_hover = "#2563EB"
        text = "#F8FAFC"
        muted = "#94A3B8"
        border = "#334155"

        self.root.configure(bg=background)

        style.configure("TFrame", background=background)
        style.configure("Modern.TFrame", background=background)
        style.configure("Card.TFrame", background=surface)

        style.configure("TLabel", background=background, foreground=text, font=("Segoe UI", 11))
        style.configure("Title.TLabel", background=background, foreground=text, font=("Segoe UI", 30, "bold"))
        style.configure("Subtitle.TLabel", background=background, foreground=muted, font=("Segoe UI", 15))
        style.configure("Section.TLabel", background=background, foreground=text, font=("Segoe UI", 18, "bold"))

        style.configure(
            "Big.TButton",
            font=("Segoe UI", 13, "bold"),
            padding=(22, 15),
            background=surface,
            foreground=text,
            bordercolor=border,
            borderwidth=1,
            relief="flat"
        )
        style.map(
            "Big.TButton",
            background=[("active", surface_hover)],
            foreground=[("active", "#FFFFFF")],
            bordercolor=[("active", primary)]
        )

        style.configure(
            "Normal.TButton",
            font=("Segoe UI", 11),
            padding=(16, 10),
            background=surface,
            foreground=text,
            bordercolor=border,
            borderwidth=1,
            relief="flat"
        )
        style.map(
            "Normal.TButton",
            background=[("active", surface_hover)],
            foreground=[("active", "#FFFFFF")],
            bordercolor=[("active", primary)]
        )

        style.configure(
            "Primary.TButton",
            font=("Segoe UI", 13, "bold"),
            padding=(22, 15),
            background=primary,
            foreground="#FFFFFF",
            borderwidth=0,
            relief="flat"
        )
        style.map("Primary.TButton", background=[("active", primary_hover)])

        style.configure(
            "TEntry",
            font=("Segoe UI", 13),
            padding=10,
            fieldbackground=surface,
            foreground=text,
            bordercolor=border,
            lightcolor=border,
            darkcolor=border
        )

        style.configure(
            "TCombobox",
            font=("Segoe UI", 13),
            padding=8,
            fieldbackground=surface,
            foreground=text,
            background=surface,
            arrowcolor=text,
            bordercolor=border
        )
        style.map(
            "TCombobox",
            fieldbackground=[("readonly", surface)],
            foreground=[("readonly", text)],
            selectbackground=[("readonly", primary)],
            selectforeground=[("readonly", "#FFFFFF")]
        )

        style.configure(
            "Treeview",
            background=surface,
            foreground=text,
            fieldbackground=surface,
            rowheight=42,
            font=("Segoe UI", 12),
            borderwidth=0
        )
        style.configure(
            "Treeview.Heading",
            background="#111827",
            foreground=text,
            font=("Segoe UI", 12, "bold"),
            padding=(12, 10),
            borderwidth=0
        )
        style.map(
            "Treeview",
            background=[("selected", primary)],
            foreground=[("selected", "#FFFFFF")]
        )
    # =========================
    # SCREEN MANAGEMENT
    # =========================        
    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()
    # =========================
    # MAIN LOGIN SCREEN
    # =========================
    def show_main_screen(self):
        self.clear_window()

        main_frame = ttk.Frame(self.root, padding=40, style="Card.TFrame")
        main_frame.pack(expand=True, ipadx=80, ipady=50)

        ttk.Label(main_frame, text="BIBLIOTEKOS TERMINALAS", style="Title.TLabel").pack(pady=(30, 10))
        ttk.Label(main_frame, text="Prisijunkite", style="Subtitle.TLabel").pack(pady=(0, 40))

        ttk.Button(main_frame, text="Bibliotekininkas", style="Big.TButton", command=self.show_librarian_login).pack(fill="x", pady=10)
        ttk.Button(main_frame, text="Skaitytojas", style="Big.TButton", command=self.show_reader_login).pack(fill="x", pady=10)
        ttk.Button(main_frame, text="Išeiti", style="Normal.TButton", command=self.root.destroy).pack(pady=(30, 0))
    # =========================
    # LIBRARIAN LOGIN
    # =========================
    def show_librarian_login(self):
        self.clear_window()

        frame = ttk.Frame(self.root, padding=40)
        frame.pack(expand=True)

        ttk.Label(frame, text="BIBLIOTEKININKO PRISIJUNGIMAS", style="Title.TLabel").pack(pady=(20, 40))
        ttk.Label(frame, text="Naudotojo vardas:").pack(anchor="w")

        username_entry = ttk.Entry(frame, width=35)
        username_entry.pack(pady=(5, 20))

        ttk.Label(frame, text="Slaptažodis:").pack(anchor="w")

        password_entry = ttk.Entry(frame, width=35, show="*")
        password_entry.pack(pady=(5, 30))

        username_entry.bind("<Return>", lambda event: login())
        password_entry.bind("<Return>", lambda event: login())

        def login():
            username = username_entry.get().strip()
            password = password_entry.get()

            if self.authentication.librarian_login(username, password):
                self.show_librarian_dashboard()
            else:
                messagebox.showerror("Klaida", "Neteisingas naudotojo vardas arba slaptažodis.")

        ttk.Button(frame, text="Prisijungti", style="Big.TButton", command=login).pack(fill="x", pady=5)
        ttk.Button(frame, text="← Grįžti", command=self.show_main_screen).pack(pady=10)

        username_entry.focus()
    # =========================
    # READER LOGIN
    # =========================
    def show_reader_login(self):
        self.clear_window()

        frame = ttk.Frame(self.root, padding=40)
        frame.pack(expand=True)

        ttk.Label(frame, text="SKAITYTOJO PRISIJUNGIMAS", style="Title.TLabel").pack(pady=(20, 40))
        ttk.Label(frame, text="Skaitytojo ID kortelės numeris:").pack(anchor="w")

        card_entry = ttk.Entry(frame, width=35)
        card_entry.pack(pady=(5, 30))

        def login():
            card_number = card_entry.get().strip()

            if not card_number:
                messagebox.showwarning("Įspėjimas", "Įveskite skaitytojo kortelės numerį.")
                return

            reader = self.library.get_reader_by_card(card_number)

            if reader is None:
                messagebox.showerror("Klaida", "Skaitytojo kortelė nerasta.")
                return

            self.show_reader_dashboard(reader)

        ttk.Button(frame, text="Prisijungti", style="Big.TButton", command=login).pack(fill="x", pady=5)
        ttk.Button(frame, text="← Grįžti", command=self.show_main_screen).pack(pady=10)

        card_entry.bind("<Return>", lambda event: login())
        card_entry.focus()
    # =========================
    # READER DASHBOARD
    # =========================
    def show_reader_dashboard(self, reader):
        self.clear_window()

        frame = ttk.Frame(self.root, padding=30)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="SKAITYTOJO PUSLAPIS", style="Title.TLabel").pack(pady=(10, 10))
        ttk.Label(frame, text=reader.name, style="Subtitle.TLabel").pack(pady=(0, 5))
        ttk.Label(frame, text=f"ID kortelė: {reader.library_card_number}").pack(pady=(0, 30))

        buttons_frame = ttk.Frame(frame)
        buttons_frame.pack()

        ttk.Button(
            buttons_frame,
            text="📚 Visos knygos",
            style="Big.TButton",
            command=lambda: self.show_books(lambda: self.show_reader_dashboard(reader))
        ).grid(row=0, column=0, padx=10, pady=10)

        ttk.Button(
            buttons_frame,
            text="🔎 Ieškoti knygos",
            style="Big.TButton",
            command=lambda: self.search_books(lambda: self.show_reader_dashboard(reader))
        ).grid(row=0, column=1, padx=10, pady=10)

        ttk.Button(
            buttons_frame,
            text="📖 Mano paskolintos knygos",
            style="Big.TButton",
            command=lambda: self.show_reader_loans(reader)
        ).grid(row=1, column=0, padx=10, pady=10)

        ttk.Button(
            buttons_frame,
            text="⚠ Mano vėluojančios knygos",
            style="Big.TButton",
            command=lambda: self.show_reader_overdue(reader)
        ).grid(row=1, column=1, padx=10, pady=10)

        ttk.Button(frame, text="Atsijungti", command=self.show_main_screen).pack(pady=40)
    # =========================
    # READER LOANS
    # =========================
    def show_reader_loans(self, reader):
        self.clear_window()

        frame = ttk.Frame(self.root, padding=30)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="MANO PASKOLINTOS KNYGOS", style="Title.TLabel").pack(pady=(10, 20))

        columns = ("book", "borrowed", "due", "status")

        table = ttk.Treeview(frame, columns=columns, show="headings", height=10)

        table.heading("book", text="Knyga")
        table.heading("borrowed", text="Paimta")
        table.heading("due", text="Terminas")
        table.heading("status", text="Būsena")

        table.column("book", width=300)
        table.column("borrowed", width=180, anchor="center")
        table.column("due", width=180, anchor="center")
        table.column("status", width=180, anchor="center")

        found = False

        for loan in self.library.loans:
            if loan.reader_id == reader.reader_id and loan.return_date is None:
                found = True
                status = "VĖLUOJA" if loan.is_overdue() else "Paskolinta"
                table.insert("", "end", values=(loan.book_title, loan.borrow_date, loan.due_date, status))

        table.pack(fill="x", padx=30, pady=(10, 15))

        if not found:
            ttk.Label(frame, text="Šiuo metu neturite paskolintų knygų.").pack(pady=15)

        ttk.Button(
            frame,
            text="← Grįžti",
            command=lambda: self.show_reader_dashboard(reader)
        ).pack(pady=15)
    # =========================
    # READER OVERDUE BOOKS
    # =========================
    def show_reader_overdue(self, reader):
        self.clear_window()

        frame = ttk.Frame(self.root, padding=30)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="MANO VĖLUOJANČIOS KNYGOS", style="Title.TLabel").pack(pady=(10, 20))

        columns = ("book", "due", "days")

        table = ttk.Treeview(frame, columns=columns, show="headings", height=10)

        table.heading("book", text="Knyga")
        table.heading("due", text="Terminas")
        table.heading("days", text="Vėluoja dienų")

        table.column("book", width=400)
        table.column("due", width=200, anchor="center")
        table.column("days", width=200, anchor="center")

        found = False

        from datetime import date

        for loan in self.library.loans:
            if loan.reader_id == reader.reader_id and loan.return_date is None and loan.is_overdue():
                found = True
                overdue_days = (date.today() - loan.due_date).days
                table.insert("", "end", values=(loan.book_title, loan.due_date, overdue_days))

        table.pack(fill="x", padx=30, pady=(10, 15))

        if not found:
            ttk.Label(frame, text="Vėluojančių knygų nėra.").pack(pady=15)

        ttk.Button(
            frame,
            text="← Grįžti",
            command=lambda: self.show_reader_dashboard(reader)
        ).pack(pady=15)
    # =========================
    # LIBRARIAN DASHBOARD
    # =========================
    def show_librarian_dashboard(self):
        self.clear_window()

        frame = ttk.Frame(self.root, padding=30)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="BIBLIOTEKININKO VALDYMAS", style="Title.TLabel").pack(pady=(10, 30))

        buttons_frame = ttk.Frame(frame)
        buttons_frame.pack()

        ttk.Button(buttons_frame, text="📚 Visos knygos", style="Big.TButton", command=self.show_books).grid(row=0, column=0, padx=10, pady=10)
        ttk.Button(buttons_frame, text="➕ Pridėti knygą", style="Big.TButton", command=self.add_book).grid(row=0, column=1, padx=10, pady=10)
        ttk.Button(buttons_frame, text="💳 Išduoti ID kortelę", style="Big.TButton", command=self.issue_library_card).grid(row=1, column=0, padx=10, pady=10)
        ttk.Button(buttons_frame, text="🔎 Ieškoti knygos", style="Big.TButton", command=self.search_books).grid(row=1, column=1, padx=10, pady=10)
        ttk.Button(buttons_frame, text="🗑 Pašalinti senas knygas", style="Big.TButton", command=self.remove_old_books).grid(row=2, column=0, padx=10, pady=10)
        ttk.Button(buttons_frame, text="📊 Statistika", style="Big.TButton", command=self.show_statistics).grid(row=2, column=1, padx=10, pady=10)
        ttk.Button(buttons_frame, text="⚠ Vėluojančios knygos", style="Big.TButton", command=self.show_overdue_books).grid(row=3, column=0, padx=10, pady=10)
        ttk.Button(buttons_frame, text="📖 Pridėti paskolą", style="Big.TButton", command=self.add_loan).grid(row=3, column=1, padx=10, pady=10)
        ttk.Button(buttons_frame, text="↩ Grąžinti knygą", style="Big.TButton", command=self.return_book).grid(row=4, column=0, padx=10, pady=10)
        ttk.Button(buttons_frame, text="📦 Senų knygų archyvas", style="Big.TButton", command=self.show_removed_books).grid(row=4, column=1, padx=10, pady=10)

        ttk.Button(frame, text="Atsijungti", command=self.show_main_screen).pack(pady=40)
    # =========================
    # BOOK LIST AND SEARCH
    # =========================
    def show_books(self, back_command=None):
        self.clear_window()

        frame = ttk.Frame(self.root, padding=30)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="VISOS KNYGOS", style="Title.TLabel").pack(pady=(10, 15))
        ttk.Label(frame, text="Ieškoti pagal pavadinimą, autorių, metus arba žanrą:").pack(pady=(5, 5))

        search_var = tk.StringVar()
        search_entry = ttk.Entry(frame, textvariable=search_var, width=50, style="TEntry")
        search_entry.pack(pady=(5, 15))

        columns = ("title", "author", "year", "genre", "quantity", "available")
        table = ttk.Treeview(frame, columns=columns, show="headings", height=10)

        table.heading("title", text="Pavadinimas")
        table.heading("author", text="Autorius")
        table.heading("year", text="Metai")
        table.heading("genre", text="Žanras")
        table.heading("quantity", text="Kiekis")
        table.heading("available", text="Laisva")

        table.column("title", width=280)
        table.column("author", width=240)
        table.column("year", width=100, anchor="center")
        table.column("genre", width=180)
        table.column("quantity", width=120, anchor="center")
        table.column("available", width=120, anchor="center")

        table.pack(fill="x", padx=30, pady=(10, 15))

        def update_table(*args):
            query = search_var.get().strip().lower()

            for item in table.get_children():
                table.delete(item)

            for book in self.library.get_all_books():
                searchable_text = (
                    f"{book.title} "
                    f"{book.author} "
                    f"{book.publication_year} "
                    f"{book.genre}"
                ).lower()

                if not query or query in searchable_text:
                    table.insert(
                        "",
                        "end",
                        values=(
                            book.title,
                            book.author,
                            book.publication_year,
                            book.genre,
                            book.quantity,
                            book.available_quantity
                        )
                    )

        search_var.trace_add("write", update_table)

        def search_input(event=None):
            query = search_var.get().strip()

            if not query:
                messagebox.showwarning(
                    "Įspėjimas",
                    "Įveskite paieškos žodį."
                )
                return

            update_table()

        search_entry.bind("<Return>", search_input)

        update_table()

        ttk.Button(
            frame,
            text="← Grįžti",
            command=back_command or self.show_librarian_dashboard
        ).pack(pady=15)

        search_entry.focus()
    # =========================
    # ADD BOOK
    # =========================
    def add_book(self):
        self.clear_window()

        frame = ttk.Frame(self.root, padding=40)
        frame.pack(expand=True)

        ttk.Label(frame, text="PRIDĖTI KNYGĄ", style="Title.TLabel").pack(pady=(10, 30))

        ttk.Label(frame, text="Knygos pavadinimas:").pack(anchor="w")
        title_entry = ttk.Entry(frame, width=40)
        title_entry.pack(pady=(5, 15))

        ttk.Label(frame, text="Autorius:").pack(anchor="w")
        author_entry = ttk.Entry(frame, width=40)
        author_entry.pack(pady=(5, 15))

        ttk.Label(frame, text="Išleidimo metai:").pack(anchor="w")
        year_entry = ttk.Entry(frame, width=40)
        year_entry.pack(pady=(5, 15))

        ttk.Label(frame, text="Žanras:").pack(anchor="w")
        genre_entry = ttk.Entry(frame, width=40)
        genre_entry.pack(pady=(5, 15))

        ttk.Label(frame, text="Kiekis:").pack(anchor="w")
        quantity_entry = ttk.Entry(frame, width=40)
        quantity_entry.pack(pady=(5, 25))

        def save_book():
            title = title_entry.get().strip()
            author = author_entry.get().strip()
            year = year_entry.get().strip()
            genre = genre_entry.get().strip()
            quantity = quantity_entry.get().strip()

            if not all([title, author, year, genre, quantity]):
                messagebox.showwarning(
                    "Įspėjimas",
                    "Užpildykite visus laukelius."
                )
                return

            try:
                year = int(year)
                quantity = int(quantity)

                if quantity <= 0:
                    raise ValueError

            except ValueError:
                messagebox.showerror(
                    "Klaida",
                    "Metai ir kiekis turi būti skaičiai.\n"
                    "Kiekis turi būti didesnis už 0."
                )
                return

            book, message = self.library.add_book(
                title, author, year, genre, quantity
            )

            if book is not None:
             messagebox.showinfo("Pavyko", message)
             self.show_books()
            else:
                messagebox.showerror("Klaida", message)

        ttk.Button(
            frame,
            text="Pridėti knygą",
            style="Big.TButton",
            command=save_book
        ).pack(fill="x", pady=5)

        ttk.Button(
            frame,
            text="← Grįžti",
            command=self.show_librarian_dashboard
        ).pack(pady=10)

        # ENTER = SAVE
        for entry in (title_entry, author_entry, year_entry, genre_entry, quantity_entry):
            entry.bind("<Return>", lambda event: save_book())

        title_entry.focus()
    # =========================
    # REMOVE OLD BOOKS
    # =========================
    def remove_old_books(self):
        self.clear_window()

        frame = ttk.Frame(self.root, padding=40)
        frame.pack(expand=True)

        ttk.Label(frame, text="PAŠALINTI SENAS KNYGAS", style="Title.TLabel").pack(pady=(10, 30))
        ttk.Label(frame, text="Bus pašalintos knygos, senesnės nei 100 metų.").pack(pady=(0, 20))
        ttk.Label(frame, text="Dabartiniai metai:").pack(anchor="w")

        vcmd = (self.root.register(lambda value: value.isdigit() or value == ""), "%P")

        year_entry = ttk.Entry(frame, width=30, validate="key", validatecommand=vcmd)
        year_entry.pack(pady=(5, 25))
        year_entry.insert(0, "2026")

        def remove_books():
            year = year_entry.get().strip()

            try:
                year = int(year)
            except ValueError:
                messagebox.showerror("Klaida", "Metai turi būti skaičius.")
                return

            removed, blocked = self.library.remove_old_books(year)
            result_text = ""

            if removed:
                result_text += "PAŠALINTOS KNYGOS:\n\n"

                for book in removed:
                    result_text += f"• {book.title} ({book.publication_year})\n"

            if blocked:
                if result_text:
                    result_text += "\n"

                result_text += "NEPAŠALINTOS KNYGOS (yra išduotų kopijų):\n\n"

                for book in blocked:
                    borrowed = book.quantity - book.available_quantity
                    result_text += f"• {book.title} ({book.publication_year})\n"
                    result_text += f"  Išduota kopijų: {borrowed}\n"

            if result_text:
                messagebox.showinfo("Senų knygų rezultatas", result_text)
            else:
                messagebox.showinfo("Rezultatas", "Senesnių nei 100 metų knygų nerasta.")

        ttk.Button(frame, text="Pašalinti senas knygas", style="Big.TButton", command=remove_books).pack(fill="x", pady=5)
        ttk.Button(frame, text="← Grįžti", command=self.show_librarian_dashboard).pack(pady=10)

        year_entry.bind("<Return>", lambda event: remove_books())
        year_entry.focus()
    # =========================
    # REMOVED BOOK ARCHIVE
    # =========================
    def show_removed_books(self):
        self.clear_window()

        frame = ttk.Frame(self.root, padding=30)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="PAŠALINTŲ SENŲ KNYGŲ ARCHYVAS", style="Title.TLabel").pack(pady=(10, 20))
        ttk.Label(frame, text="Ieškoti pagal pavadinimą, autorių, metus arba žanrą:").pack(pady=(5, 5))

        search_var = tk.StringVar()
        search_entry = ttk.Entry(frame, textvariable=search_var, width=50, style="TEntry")
        search_entry.pack(pady=(5, 15))

        columns = ("title", "author", "year", "genre", "quantity")
        table = ttk.Treeview(frame, columns=columns, show="headings", height=10)

        table.heading("title", text="Pavadinimas")
        table.heading("author", text="Autorius")
        table.heading("year", text="Metai")
        table.heading("genre", text="Žanras")
        table.heading("quantity", text="Kiekis")

        table.column("title", width=280)
        table.column("author", width=240)
        table.column("year", width=100, anchor="center")
        table.column("genre", width=180)
        table.column("quantity", width=120, anchor="center")

        table.pack(fill="x", padx=30, pady=(10, 15))

        def update_table(*args):
            query = search_var.get().lower().strip()

            for item in table.get_children():
                table.delete(item)

            for book in self.library.removed_books:
                if query:
                    searchable_text = f"{book['title']} {book['author']} {book['publication_year']} {book['genre']}".lower()

                    if query not in searchable_text:
                        continue

                table.insert(
                    "",
                    "end",
                    values=(
                        book["title"],
                        book["author"],
                        book["publication_year"],
                        book["genre"],
                        book["quantity"]
                    )
                )

        search_var.trace_add("write", update_table)


        def search_input(event=None):
            query = search_var.get().strip()

            if not query:
                messagebox.showwarning(
                    "Įspėjimas",
                    "Įveskite paieškos žodį."
                )
                return

            update_table()


        search_entry.bind("<Return>", search_input)

        update_table()

        if not self.library.removed_books:
            ttk.Label(frame, text="Pašalintų knygų archyvas tuščias.", style="Subtitle.TLabel").pack(pady=15)

        ttk.Button(frame, text="← Grįžti", command=self.show_librarian_dashboard).pack(pady=15)

        search_entry.focus()
    # =========================
    # MANUAL BOOK SEARCH
    # =========================
    def search_books(self, back_command=None):
        self.clear_window()

        frame = ttk.Frame(self.root, padding=30)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="IEŠKOTI KNYGOS", style="Title.TLabel").pack(pady=(10, 20))

        search_frame = ttk.Frame(frame)
        search_frame.pack(pady=10)

        ttk.Label(search_frame, text="Įveskite pavadinimą, autorių arba žanrą:").pack(side="left", padx=10)

        search_entry = ttk.Entry(search_frame, width=35)
        search_entry.pack(side="left", padx=10)

        columns = ("title", "author", "year", "genre", "quantity", "available")
        tree = ttk.Treeview(frame, columns=columns, show="headings", height=10)

        tree.heading("title", text="Pavadinimas")
        tree.heading("author", text="Autorius")
        tree.heading("year", text="Metai")
        tree.heading("genre", text="Žanras")
        tree.heading("quantity", text="Kiekis")
        tree.heading("available", text="Laisva")

        tree.column("title", width=280)
        tree.column("author", width=240)
        tree.column("year", width=100, anchor="center")
        tree.column("genre", width=180)
        tree.column("quantity", width=120, anchor="center")
        tree.column("available", width=120, anchor="center")

        tree.pack(fill="x", padx=30, pady=(15, 10))

        def perform_search():
            query = search_entry.get().strip()

            for item in tree.get_children():
                tree.delete(item)

            if not query:
                messagebox.showwarning("Įspėjimas", "Įveskite paieškos žodį.")
                return

            results = self.library.search_books(query)

            if not results:
                messagebox.showinfo("Rezultatas", "Knygų pagal jūsų paiešką nerasta.")
                return

            for book in results:
                tree.insert(
                    "",
                    "end",
                    values=(
                        book.title,
                        book.author,
                        book.publication_year,
                        book.genre,
                        book.quantity,
                        book.available_quantity
                    )
                )

        ttk.Button(frame, text="Ieškoti", style="Normal.TButton", command=perform_search, width=20).pack(pady=15)
        ttk.Button(frame, text="← Grįžti", command=back_command or self.show_librarian_dashboard).pack(pady=10)

        search_entry.focus()
        search_entry.bind("<Return>", lambda event: perform_search())
    # =========================
    # OVERDUE LOANS
    # =========================
    def show_overdue_books(self, back_command=None):
        self.clear_window()

        frame = ttk.Frame(self.root, padding=30)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="VĖLUOJANČIOS KNYGOS", style="Title.TLabel").pack(pady=(10, 20))

        columns = ("book", "reader", "borrow_date", "due_date", "overdue_days")
        table = ttk.Treeview(frame, columns=columns, show="headings", height=10)

        table.heading("book", text="Knyga")
        table.heading("reader", text="Skaitytojas")
        table.heading("borrow_date", text="Paimta")
        table.heading("due_date", text="Terminas")
        table.heading("overdue_days", text="Vėluoja dienų")

        table.column("book", width=250)
        table.column("reader", width=250)
        table.column("borrow_date", width=130, anchor="center")
        table.column("due_date", width=130, anchor="center")
        table.column("overdue_days", width=130, anchor="center")

        overdue_loans = self.library.get_overdue_loans()

        from datetime import date

        for loan in overdue_loans:
            reader = self.library.get_reader(loan.reader_id)
            reader_display = (
                f"{reader.name} ID {reader.library_card_number}"
                if reader
                else loan.reader_id
            )
            overdue_days = (date.today() - loan.due_date).days

            table.insert(
                "",
                "end",
                values=(
                    loan.book_title,
                    reader_display,
                    loan.borrow_date,
                    loan.due_date,
                    overdue_days
                )
            )

        table.pack(fill="x", padx=30, pady=10)

        if not overdue_loans:
            ttk.Label(
                frame,
                text="Šiuo metu nėra vėluojančių knygų.",
                style="Subtitle.TLabel"
            ).pack(pady=20)

        ttk.Button(
            frame,
            text="← Grįžti",
            command=back_command or self.show_librarian_dashboard
        ).pack(pady=15)
    # =========================
    # CREATE NEW LOAN
    # =========================
    # Allows the librarian to select an available book and reader.
    # Borrowing is blocked when the reader has an overdue loan.
    def add_loan(self):
        self.clear_window()

        frame = ttk.Frame(self.root, padding=30)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="PRIDĖTI PASKOLĄ", style="Title.TLabel").pack(pady=(10, 30))

        ttk.Label(frame, text="Ieškoti knygos:").pack(pady=(5, 5))
        search_entry = ttk.Entry(frame, width=50)
        search_entry.pack(pady=5)

        ttk.Label(frame, text="Pasirinkite knygą:").pack(pady=(15, 5))
        book_var = tk.StringVar()
        book_combo = ttk.Combobox(frame, textvariable=book_var, width=47, state="readonly")
        book_combo.pack(pady=5)

        ttk.Label(frame, text="Ieškoti skaitytojo:").pack(pady=(20, 5))

        reader_search_var = tk.StringVar()
        reader_search = ttk.Entry(
            frame,
            textvariable=reader_search_var,
            width=47,
            style="TEntry"
            )
        reader_search.pack(pady=5)

        ttk.Label(frame, text="Pasirinkite skaitytojo kortelę:").pack(pady=(10, 5))

        card_var = tk.StringVar()
        card_combo = ttk.Combobox(
            frame,
            textvariable=card_var,
            width=47,
            state="readonly"
        )
        card_combo.pack(pady=5)

        def get_available_books():
            return [book for book in self.library.books if book.available_quantity > 0]

        available_books = get_available_books()
        # Filters available books using the book search field.
        def update_books(*args):
            query = search_entry.get().strip().lower()

            if not query:
                book_combo["values"] = [book.title for book in available_books]
                if available_books:
                    book_combo.current(0)
                else:
                    book_combo.set("")
                return

            filtered_books = [
                book for book in available_books
                if query in book.title.lower()
                or query in book.author.lower()
                or query in book.genre.lower()
            ]

            book_combo["values"] = [book.title for book in filtered_books]

            if filtered_books:
                book_combo.current(0)
            else:
                book_combo.set("")

        update_books()
        search_entry.bind("<KeyRelease>", update_books)

        def search_input(event=None):
            query = search_entry.get().strip()

            if not query:
                messagebox.showwarning(
                    "Įspėjimas",
                    "Įveskite paieškos žodį."
                )
                return

            update_books()

        search_entry.bind("<Return>", search_input)

        cards = self.library.cards
        card_display_map = {}

        for card in cards:
            reader = self.library.get_reader_by_card(card.card_number)

            if reader:
                display_name = f"{reader.name} ID {card.card_number}"
                card_display_map[display_name] = card.card_number
        # Filters readers using name or library card information.
        def update_readers(*args):
            query = reader_search_var.get().strip().lower()

            if not query:
                filtered_readers = list(card_display_map.keys())
            else:
                filtered_readers = [
                    name for name in card_display_map
                    if query in name.lower()
                ]

            card_combo["values"] = filtered_readers

            if filtered_readers:
                card_combo.current(0)
            else:
                card_combo.set("")

        def search_reader_input(event=None):
            query = reader_search_var.get().strip()

            if not query:
                messagebox.showwarning(
                    "Įspėjimas",
                    "Įveskite skaitytojo paieškos žodį."
                )
                return

            update_readers()

        reader_search.bind("<Return>", search_reader_input)
        reader_search_var.trace_add("write", update_readers)
        update_readers()
        # Validates the selected book and reader, then creates the loan.
        # The actual borrowing rules are enforced by Library.borrow_book().
        def create_loan():
            selected_book = book_var.get()
            selected_card_display = card_var.get()
            selected_card = card_display_map.get(selected_card_display)

            if not selected_book:
                messagebox.showerror("Klaida", "Pasirinkite knygą.")
                return

            if not selected_card:
                messagebox.showerror("Klaida", "Pasirinkite skaitytojo kortelę.")
                return

            success, result = self.library.borrow_book(selected_card, selected_book)

            if not success:
                reader = self.library.get_reader_by_card(selected_card)
                overdue_text = ""

                if reader:
                    overdue_loans = [
                        loan for loan in self.library.loans
                        if loan.reader_id == reader.reader_id
                        and loan.return_date is None
                        and loan.is_overdue()
                    ]

                    if overdue_loans:
                        from datetime import date

                        overdue_text = "\n\nVĖLUOJANČIOS KNYGOS:\n"

                        for loan in overdue_loans:
                            overdue_days = (date.today() - loan.due_date).days
                            overdue_text += (
                                f"• {loan.book_title}\n"
                                f"  Terminas: {loan.due_date}\n"
                                f"  Vėluoja: {overdue_days} d.\n\n"
                            )

                messagebox.showerror(
                    "Negalima paskolinti knygos",
                    "Skaitytojas turi vėluojančią knygą."
                    f"{overdue_text}"
                    "Pirmiausia reikia grąžinti vėluojančią knygą."
                )
                return

            messagebox.showinfo(
                "Knyga paskolinta!",
                f"Knyga „{selected_book}“ paskolinta.\n\n"
                f"Skaitytojas: {selected_card_display}"
            )

            self.show_librarian_dashboard()

        ttk.Button(
            frame,
            text="📖 Paskolinti knygą",
            style="Big.TButton",
            command=create_loan
        ).pack(pady=30)

        ttk.Button(
            frame,
            text="← Grįžti",
            command=self.show_librarian_dashboard
        ).pack(pady=10)
    # Allows the librarian to find a reader, select one of their borrowed books,
    # and return it.
    def return_book(self):
        self.clear_window()

        frame = ttk.Frame(self.root, padding=30)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="GRĄŽINTI KNYGĄ", style="Title.TLabel").pack(pady=(10, 30))

        ttk.Label(frame, text="Ieškoti skaitytojo:").pack(pady=(5, 5))
        reader_search_var = tk.StringVar()
        reader_search = ttk.Entry(frame, textvariable=reader_search_var, width=47, style="TEntry")
        reader_search.pack(pady=5)

        ttk.Label(frame, text="Pasirinkite skaitytoją:").pack(pady=(10, 5))
        card_var = tk.StringVar()
        card_combo = ttk.Combobox(frame, textvariable=card_var, width=47, state="readonly")
        card_combo.pack(pady=5)

        ttk.Label(frame, text="Ieškoti knygos:").pack(pady=(20, 5))
        book_search_var = tk.StringVar()
        book_search = ttk.Entry(frame, textvariable=book_search_var, width=47, style="TEntry")
        book_search.pack(pady=5)

        ttk.Label(frame, text="Pasirinkite knygą:").pack(pady=(10, 5))
        book_var = tk.StringVar()
        book_combo = ttk.Combobox(frame, textvariable=book_var, width=47, state="readonly")
        book_combo.pack(pady=5)

        card_display_map = {}

        for card in self.library.cards:
            reader = self.library.get_reader_by_card(card.card_number)

            if reader:
                display_name = f"{reader.name} ID {card.card_number}"
                card_display_map[display_name] = card.card_number
        # Filters the reader dropdown based on the reader search input.
        def update_readers(*args):
            query = reader_search_var.get().strip().lower()

            if not query:
                card_combo["values"] = list(card_display_map.keys())

                if card_display_map:
                    card_combo.current(0)
                    update_books()
                else:
                    card_combo.set("")
                    book_combo["values"] = []
                    book_combo.set("")

                return

            filtered_readers = [
                name for name in card_display_map
                if query in name.lower()
            ]

            card_combo["values"] = filtered_readers

            if filtered_readers:
                card_combo.current(0)
                update_books()
            else:
                card_combo.set("")
                book_combo["values"] = []
                book_combo.set("")
        # Shows only books currently borrowed by the selected reader.
        def update_books(*args):
            card_number = card_display_map.get(card_var.get())

            book_combo["values"] = []
            book_combo.set("")

            if not card_number:
                return

            reader = self.library.get_reader_by_card(card_number)

            if reader is None:
                return

            borrowed_books = [
                loan.book_title
                for loan in self.library.loans
                if loan.reader_id == reader.reader_id
                and loan.return_date is None
            ]

            query = book_search_var.get().strip().lower()

            if not query:
                filtered_books = borrowed_books
            else:
                filtered_books = [
                    book for book in borrowed_books
                    if query in book.lower()
                ]

            book_combo["values"] = filtered_books

            if filtered_books:
                book_combo.current(0)

        reader_search_var.trace_add("write", update_readers)
        book_search_var.trace_add("write", update_books)

        card_combo.bind("<<ComboboxSelected>>", update_books)

        def search_reader_input(event=None):
            query = reader_search_var.get().strip()

            if not query:
                messagebox.showwarning(
                    "Įspėjimas",
                    "Įveskite skaitytojo paieškos žodį."
                )
                return

            update_readers()

        reader_search.bind("<Return>", search_reader_input)

        def search_book_input(event=None):
            query = book_search_var.get().strip()

            if not query:
                messagebox.showwarning(
                    "Įspėjimas",
                    "Įveskite knygos paieškos žodį."
                )
                return

            update_books()

        book_search.bind("<Return>", search_book_input)

        update_readers()
        # Validates the selection and sends the return request to Library.return_book().
        def confirm_return():
            selected_display = card_var.get()
            selected_book = book_var.get()
            card_number = card_display_map.get(selected_display)

            if not card_number:
                messagebox.showerror("Klaida", "Pasirinkite skaitytoją.")
                return

            if not selected_book:
                messagebox.showerror("Klaida", "Pasirinkite knygą.")
                return

            success, result = self.library.return_book(card_number, selected_book)

            if not success:
                messagebox.showerror("Klaida", str(result))
                return

            messagebox.showinfo(
                "Knyga grąžinta",
                f"Knyga „{selected_book}“ grąžinta.\n\nSkaitytojas: {selected_display}"
            )

            self.show_librarian_dashboard()

        ttk.Button(frame, text="↩ Grąžinti knygą", style="Big.TButton", command=confirm_return).pack(pady=30)
        ttk.Button(frame, text="← Grįžti", command=self.show_librarian_dashboard).pack(pady=10)

        reader_search.focus()
    # =========================
    # LOAN HISTORY
    # =========================
    def show_loan_history(self):
        self.clear_window()

        frame = ttk.Frame(self.root, padding=30)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="PASKOLŲ ISTORIJA", style="Title.TLabel").pack(pady=(10, 20))

        columns = ("book", "reader", "borrow_date", "due_date", "return_date", "status")
        table = ttk.Treeview(frame, columns=columns, show="headings", height=10)

        table.heading("book", text="Knyga")
        table.heading("reader", text="Skaitytojas")
        table.heading("borrow_date", text="Paimta")
        table.heading("due_date", text="Terminas")
        table.heading("return_date", text="Grąžinta")
        table.heading("status", text="Būsena")

        table.column("book", width=220)
        table.column("reader", width=250)
        table.column("borrow_date", width=120, anchor="center")
        table.column("due_date", width=120, anchor="center")
        table.column("return_date", width=120, anchor="center")
        table.column("status", width=120, anchor="center")

        for loan in self.library.loans:
            reader = self.library.get_reader(loan.reader_id)
            reader_display = (
                f"{reader.name} ID {reader.library_card_number}"
                if reader
                else loan.reader_id
            )

            if loan.return_date is None:
                status = "Paskolinta"
                return_date = "—"
            else:
                status = "Grąžinta"
                return_date = loan.return_date

            table.insert(
                "",
                "end",
                values=(
                    loan.book_title,
                    reader_display,
                    loan.borrow_date,
                    loan.due_date,
                    return_date,
                    status
                )
            )

        table.pack(fill="x", padx=30, pady=(10, 15))

        if not self.library.loans:
            ttk.Label(frame, text="Paskolų istorija tuščia.", style="Subtitle.TLabel").pack(pady=20)

        ttk.Button(frame, text="← Grįžti", command=self.show_librarian_dashboard).pack(pady=15)
    # =========================
    # LIBRARY CARD ISSUING
    # =========================
    def issue_library_card(self):
        self.clear_window()

        frame = ttk.Frame(self.root, padding=40)
        frame.pack(expand=True)

        ttk.Label(frame, text="IŠDUOTI SKAITYTOJO ID KORTELĘ", style="Title.TLabel").pack(pady=(10, 30))

        ttk.Label(frame, text="Vardas:").pack(anchor="w")
        name_entry = ttk.Entry(frame, width=40)
        name_entry.pack(pady=(5, 15))

        ttk.Label(frame, text="Pavardė:").pack(anchor="w")
        surname_entry = ttk.Entry(frame, width=40)
        surname_entry.pack(pady=(5, 25))

        def issue_card():
            name = name_entry.get().strip()
            surname = surname_entry.get().strip()

            if not name or not surname:
                messagebox.showwarning("Įspėjimas", "Įveskite vardą ir pavardę.")
                return

            full_name = f"{name} {surname}"
            reader = self.library.register_reader(full_name)
            card = self.library.register_card(reader.reader_id)

            if card is None:
                messagebox.showerror("Klaida", "Nepavyko išduoti kortelės.")
                return

            messagebox.showinfo(
                "Kortelė išduota",
                f"Kortelė sėkmingai išduota!\n\n"
                f"Skaitytojas: {full_name}\n"
                f"ID: {card.card_number}"
            )

            self.show_librarian_dashboard()

        ttk.Button(frame, text="💳 Išduoti kortelę", style="Big.TButton", command=issue_card).pack(fill="x", pady=10)
        ttk.Button(frame, text="← Grįžti", command=self.show_librarian_dashboard).pack(pady=10)

        name_entry.bind("<Return>", lambda event: issue_card())
        surname_entry.bind("<Return>", lambda event: issue_card())

        name_entry.focus()
    # =========================
    # LIBRARY STATISTICS
    # =========================
    def show_statistics(self):
        self.clear_window()

        frame = ttk.Frame(self.root, padding=30)
        frame.pack(fill="both", expand=True)

        ttk.Label(frame, text="BIBLIOTEKOS STATISTIKA", style="Title.TLabel").pack(pady=(10, 25))

        total_titles = len(self.library.books)
        total_copies = sum(book.quantity for book in self.library.books)
        available_copies = sum(book.available_quantity for book in self.library.books)
        borrowed_copies = total_copies - available_copies
        total_readers = len(self.library.readers)
        total_cards = len(self.library.cards)
        total_loans = len(self.library.loans)

        active_loans = sum(
            1 for loan in self.library.loans
            if loan.return_date is None
        )

        overdue_loans = len(self.library.get_overdue_loans())
        average_overdue = overdue_loans / total_loans if total_loans > 0 else 0

        genre_books = {}

        for book in self.library.books:
            genre_books[book.genre] = genre_books.get(book.genre, 0) + book.quantity

        most_books_genre = "Nėra duomenų"
        most_books_quantity = 0

        if genre_books:
            most_books_genre = max(genre_books, key=genre_books.get)
            most_books_quantity = genre_books[most_books_genre]

        borrowed_genres = {}

        for loan in self.library.loans:
            book = self.library.get_book(loan.book_title)

            if book:
                borrowed_genres[book.genre] = borrowed_genres.get(book.genre, 0) + 1

        most_borrowed_genre = "Nėra duomenų"
        most_borrowed_count = 0

        if borrowed_genres:
            most_borrowed_genre = max(borrowed_genres, key=borrowed_genres.get)
            most_borrowed_count = borrowed_genres[most_borrowed_genre]

        stats_text = (
            f"📚 Knygų pavadinimų: {total_titles}\n\n"
            f"📦 Visų knygų kopijų: {total_copies}\n"
            f"✅ Laisvų kopijų: {available_copies}\n"
            f"📖 Paskolintų kopijų: {borrowed_copies}\n\n"
            f"👤 Skaitytojų: {total_readers}\n"
            f"💳 Išduotų kortelių: {total_cards}\n\n"
            f"📋 Visų paskolų: {total_loans}\n"
            f"📘 Aktyvių paskolų: {active_loans}\n"
            f"⚠ Vėluojančių paskolų: {overdue_loans}\n"
            f"📊 Vidutinis vėluojančių paskolų kiekis: {average_overdue:.2f}\n\n"
            f"🏆 Daugiausiai kopijų turintis žanras:\n"
            f"   {most_books_genre} ({most_books_quantity})\n\n"
            f"🔥 Dažniausiai skolintas žanras:\n"
            f"   {most_borrowed_genre} ({most_borrowed_count} paskolų)"
        )

        ttk.Label(frame, text=stats_text, justify="left", font=("Arial", 14)).pack(anchor="center", pady=20)
        ttk.Button(frame, text="← Grįžti", command=self.show_librarian_dashboard).pack(pady=20)