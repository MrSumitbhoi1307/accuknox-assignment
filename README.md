# AccuKnox Assignment: AI Security Engineer Trainee

This repository contains my Python assignment solutions, including API integration, SQLite database operations, CSV data importing, and data visualization.

## Progress

| Task | Status |
|---|---|
| Assignment 1, Q1: Books API to SQLite | Done |
| Assignment 1, Q2: Scores Average and Bar Chart | Done |
| Assignment 1, Q3: CSV to SQLite | Done |
| Assignment 1, Q4 and Q5: Code Links | Pending |
| Assignment 2: Written Answers | Pending |
| Assignment 3: Project Write-up | Pending |

## Requirements

- Python 3.x
- Install required libraries:

```bash
pip install requests matplotlib
```

**Note:** Q3 uses only Python standard library modules. No additional packages are required for Q3.

---

## Assignment 1, Q1: Books API to SQLite

### What it does

This program fetches programming books from the Open Library API and stores their details in an SQLite database. It saves the book title, author, and first publication year, then displays the stored records.

### How to Run

```bash
python assignment-1/q1_books_api.py
```

### How it works

- `fetch_books()`: Sends a GET request to the Open Library API and retrieves book information in JSON format.
- `save_books()`: Creates an SQLite table and inserts book details into the database.
- `show_books()`: Retrieves stored book records and displays them in the terminal.

### Error Handling

- API request failures are handled using `requests.RequestException`.
- Invalid JSON responses are handled using `ValueError`.
- Database errors are handled using `sqlite3.Error`.
- The program stops with an error message if the API or database operation fails.

### Assumptions

1. I selected the `subjects/programming` endpoint because the assignment focuses on retrieving programming-related books.
2. Only the first author is stored when a book has multiple authors.
3. If the publication year is missing, `NULL` is stored in the database.
4. Duplicate books are avoided using a `UNIQUE` constraint on the book key and `INSERT OR IGNORE`.
5. The book information is stored as returned by the API without manually modifying the source data. For example, *The Art of Computer Programming* is returned with the publication year 1922, and I have kept that value unchanged.

---

## Assignment 1, Q2: Scores Average and Bar Chart

### Description

This program fetches student scores from a public JSON URL hosted on GitHub, calculates the average score, and displays individual student scores using a Matplotlib bar chart.

### Data Source

Since there was no public API available for student scores, I created my own JSON file and hosted it on GitHub.

### How to Run

Install the required libraries:

```bash
pip install requests matplotlib
```

Run the program from the repository's root directory:

```bash
python assignment-1/q2_scores_chart.py
```

### Output

The program displays:

- Total number of students.
- Average student score.
- Bar chart showing individual student scores.
- A horizontal dashed line representing the average score.

The chart is saved at:

`assignment-1/scores_chart.png`

### Assumptions

1. The JSON response contains a list of student records.
2. Every student has a `name` and `score` field.
3. Scores are numeric values between 0 and 100.
4. The chart is saved inside the `assignment-1` directory when the program is executed from the repository root.

---

## Assignment 1, Q3: CSV Import to SQLite

### Description

This Python program reads user names and email addresses from a CSV file and stores them in an SQLite database.

### CSV File Format

The first row of the CSV file must contain the column headers:

```csv
name,email
Neha,neha@example.com
Sumit,sumit@example.com
Rahul,rahul@example.com
```

The program uses these headers to identify the name and email fields. This header format is important because incorrect or missing headers can cause the program to read empty values.

### Duplicate Email Handling

The email column has a `UNIQUE` constraint.

`INSERT OR IGNORE` prevents duplicate email records from being inserted into the database. If the same email already exists, that row is skipped.

### Empty Row Handling

Rows with missing names or email addresses are skipped to prevent incomplete records from being inserted.

### Email Validation

A basic email validation checks whether the email address contains the `@` symbol. Rows without `@` are skipped.

### Database Location

The database file `users.db` is created in the same directory as `q3_csv_import.py`.

The CSV file `users.csv` is also read from the same directory.

### How to Run

```bash
python assignment-1/q3_csv_import.py
```

### Output and Import Summary

The program displays the stored user records and prints an import summary containing:

- Total CSV Rows
- Inserted Users
- Skipped Users

The skipped count includes empty or invalid rows and duplicate email addresses.

### Duplicate Handling on Repeated Execution

Running the program multiple times does not insert duplicate email records because the email column has a `UNIQUE` constraint and the program uses `INSERT OR IGNORE`.

Existing records remain in the database, and only new valid email addresses are inserted.

### Assumptions

1. The first row of `users.csv` contains the headers `name,email`.
2. Each valid user record contains a name and email address.
3. Email addresses must contain the `@` symbol.
4. Duplicate email addresses are not inserted.
5. Empty names and email addresses are skipped.
6. The SQLite database is stored in the same directory as the Python script.

---

## Note on My Background

I have mainly worked with JavaScript and the MERN stack. I learned and applied Python concepts while completing this assignment, including API integration, file handling, SQLite database operations, and data visualization.