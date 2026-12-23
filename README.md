<div align="center">

# Library Management System

A desktop library administration and book lending application.

![Python](https://img.shields.io/badge/Python-3.14-blue)
![GUI](https://img.shields.io/badge/GUI-Tkinter-green)
![Storage](https://img.shields.io/badge/Storage-JSON-orange)
![Platform](https://img.shields.io/badge/Platform-Windows-blue)

</div>

## Overview

Library Management System is a Python desktop application
designed to manage library operations, book inventories,
reader accounts and lending activities.

The application provides separate interfaces for librarians
and readers, with a Lithuanian-language graphical interface.

## Features

### Librarian
- Book inventory management
- Reader registration
- Library card issuance
- Book borrowing and returns
- Overdue loan monitoring
- Removed books archive

### Reader
- Login using a library card
- Book catalogue search
- Borrowed books overview
- Overdue loans overview

### Application
- Fullscreen graphical interface
- Dark theme
- Persistent JSON storage
- Book availability validation
- Overdue borrowing restrictions
- Modular object-oriented architecture

## Technology Stack

- Python
- Tkinter
- JSON
- Object-oriented programming
- PyInstaller

## Project Structure

| Directory or file | Responsibility |
|---|---|
| models/ | Book, reader, loan and library card models |
| services/ | Business logic and authentication |
| storage/ | JSON data persistence |
| ui/ | Graphical user interface |
| main.py | Application entry point |

## Getting Started

Clone the repository:

~~~powershell
git clone https://github.com/justasGLOD/library-management-system.git
cd library-management-system
python -m venv .venv
.\.venv\Scripts\python.exe main.py
~~~

Python must include Tkinter. No external runtime packages
are required.

## Demonstration Login

| Field | Value |
|---|---|
| Username | demo-librarian |
| Password | demo-library |

To use the reader interface, register a fictional reader
and issue a library card through the librarian dashboard.

These public demonstration credentials are not intended
for production use.

## Build Windows Executable

~~~powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt

.\.venv\Scripts\python.exe -m PyInstaller --onefile --windowed --name LibraryManagement main.py
~~~

The executable will appear in the dist directory.

## Data Storage

Portfolio records are stored locally under:

~~~
%LOCALAPPDATA%\LibraryManagementPortfolio\data\
~~~

No original reader records are included in the repository.

## Limitations

This application is an educational portfolio project,
using local JSON storage and simplified authentication.
It is not designed for production or multi-user deployment.

## Author

**Justas Glodenis**

GitHub: [justasGLOD](https://github.com/justasGLOD)

---
Built as a Python desktop application and object-oriented
programming portfolio project.
