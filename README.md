# Library Management System (Python + MySQL)

A menu-driven, command-line Library Management System built with **Python** and **MySQL**. The project uses separate Python modules for student, book, and borrowing-record operations, with SQL queries executed through `mysql-connector-python`.

The current implementation focuses on viewing, searching, filtering, and checking library records. The main menu also outlines the next stage of development: updating records and implementing the complete issue/return workflow.

## Project screenshots

The screenshots below are the actual terminal captures stored in `assets/screenshots/` in this repository.

### Main menu
![Library Management System main menu](assets/screenshots/main-menu.png)

### Student records
![Student display menu and student records](assets/screenshots/student-records.png)

### Book catalogue
![Book catalogue output](assets/screenshots/books-catalog.png)

### Available student streams
![Distinct student streams output](assets/screenshots/distinct-streams.png)

## Features implemented

### Student records
The student display menu currently provides:

- [x] Display all students.
- [x] Display distinct student streams.
- [x] List students who have borrowed books (the menu currently collects a limit; verify the function call uses that value).
- [x] Filter students by stream.
- [x] Find students with a specified minimum number of pending books.
- [x] List students with no pending books.
- [x] Search for a student by roll number.
- [x] Check whether a student name exists.
- [x] Check whether a student roll number exists.
- [x] Display top borrowers based on pending-book count.

### Book records
The book display module currently provides:

- [x] Display all books.
- [x] Display distinct book subjects.
- [x] Filter books by subject.
- [x] Display distinct authors.
- [x] Count books grouped by subject.
- [x] Display book counts for a selected subject.
- [x] Search books by author.
- [x] Filter books by a price range.
- [x] Display currently available books.
- [x] Search for a book by ID (function exists in the display module; the current menu branch needs to call it correctly).
- [x] Search for a book by title.
- [x] Filter books by an availability threshold.
- [x] Check whether a book title exists.

### Borrowing records
The borrowing display module currently provides:

- [x] Display all borrowing records.
- [x] Find borrowing records by student roll number.
- [x] Find borrowing records by student name.
- [x] Find borrowing records by book title.
- [x] Check whether a particular student has borrowed a particular book.
- [x] Count the books borrowed by a student name.
- [x] Count the number of copies lent out for each book.
- [x] Count the number of copies lent out for a selected book.
- [x] Display issue dates and fine fields in borrowing records.

### Project and database setup
- [x] Separate modules for student, book, and borrowing-record display operations.
- [x] Shared MySQL connection module.
- [x] Database credentials loaded from environment variables using `python-dotenv`.
- [x] Parameterized SQL queries for user-provided search/filter values in the implemented functions.
- [x] Terminal output formatting using ANSI colour codes.
- [x] SQL schema script for creating the database tables.
- [x] Git ignore rules for environment files, Python cache files, virtual environments, and logs.

## Current project structure

```text
library-management-system-project/
├── main.py
├── connect.py
├── color.py
├── display_student.py
├── display_books.py
├── display_borrow.py
├── fine_update.py
├── schema.sql
├── queries.sql
├── .gitignore
└── .env                 # local only; not committed
```

Additional SQL working files and test/scratch scripts may also be present in the repository.

## Tech stack

- **Language:** Python
- **Database:** MySQL
- **Database connector:** `mysql-connector-python`
- **Environment configuration:** `python-dotenv`
- **Interface:** Command-line interface (CLI)
- **Version control:** Git and GitHub

## Prerequisites

Install the following before running the project:

- Python 3
- MySQL Server
- pip

Install the Python dependencies:

```bash
pip install mysql-connector-python python-dotenv
```

You can also add these packages to a `requirements.txt` file:

```text
mysql-connector-python
python-dotenv
```

## Database configuration

1. Start your MySQL server.
2. Create a local `.env` file in the project root.
3. Add your database connection settings:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=your_mysql_username
DB_PASSWORD=your_mysql_password
DB_DATABASE=hello_world
```

The application loads these values in `connect.py` using `load_dotenv()` and `os.getenv()`.

**Security:** The `.env` file contains credentials and must remain local. It is excluded through `.gitignore`. Do not commit or publish it. If credentials have ever been pushed to a remote repository, change/rotate them.

## Database schema

The schema script defines four tables:

| Table | Purpose |
|---|---|
| `category` | Stores book categories/types. |
| `books` | Stores book details, inventory totals, availability, price, and description. |
| `student` | Stores student details and borrowed/returned/pending counters. |
| `borrow` | Stores borrowing transactions, including student/book references, issue date, and fine. |

The schema uses primary keys, foreign keys, and default values to structure the data.

> **Important:** Review `schema.sql` before running it. It currently begins with `DROP DATABASE IF EXISTS hello_world;`, which deletes the existing `hello_world` database and its data before recreating it. Back up any data you need, or remove/change that statement before running the script against an existing database.

## Run the application

After configuring MySQL and the `.env` file:

```bash
python main.py
```

Use the displayed menu to navigate between student, book, and borrowing-record views. Enter `-10` in a submenu to return to the main menu, or use it in the main menu to exit.

## Work remaining

The following operations are listed in `main.py` but are currently placeholders (`pass`) and have not yet been implemented:

- [ ] Update student records (`update_student`).
- [ ] Update book records (`update_books`).
- [ ] Update borrowing records (`update_borrow`).
- [ ] Implement the book-issuing workflow (`issue_book`).
- [ ] Implement the book-return workflow (`return_book`).
- [ ] Implement the records consistency/checking workflow (`records_check`).
- [ ] Connect the above operations to their corresponding main-menu options.
- [ ] Complete and integrate the fine calculation/update logic in `fine_update.py`.
- [ ] Add input validation and more robust handling for invalid menu input and database errors.
- [ ] Test the complete workflows against a configured MySQL database.

## Notes and known follow-ups

- The book menu in `main.py` currently has a mismatch between the labels for searching by title and by book ID. The ID-search menu branch should call the existing `fetch_book_by_id()` function; verify and correct the menu mapping.
- The top-borrowers menu asks for a limit, but the current call uses a fixed value (`num=4`) instead of the entered variable. Pass the entered value to the function.
- The current project is a CLI application; a graphical or web interface is not part of the implemented functionality.


## Useful links

Add or replace these links as the project grows:

- **GitHub repository:** [Add repository link](#)
- **Live demo / video walkthrough:** [Add demo link](#)
- **Project presentation:** [Add presentation link](#)
- **Project documentation:** [Add documentation link](#)
- **Database design / ER diagram:** [Add ER diagram link](#)
- **Development notes:** [Add notes link](#)
- **Future deployment:** [Add deployment link](#)

## Project status

**In progress.** The read/display/search functionality for student, book, and borrowing records is implemented in separate modules. Record updates, issuing and returning books, fine processing, and end-to-end validation are the next major milestones.
