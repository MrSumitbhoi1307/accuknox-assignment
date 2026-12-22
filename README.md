# AccuKnox Assignment – AI Security Engineer Trainee

This repository contains my solutions for the AccuKnox AI Security Engineer Trainee assignment.

The assignment includes Python programming, API integration, SQLite database operations, CSV data processing, data visualization, database workflows, LLM concepts, vector databases, and project documentation.

## Progress

| Task | Status |
|---|---|
| Assignment 1, Q1: Books API to SQLite | Done |
| Assignment 1, Q2: Scores Average and Bar Chart | Done |
| Assignment 1, Q3: CSV to SQLite | Done |
| Assignment 1, Q4: Most Complex Python Code | Done |
| Assignment 1, Q5: Most Complex Database Code | Done |
| Assignment 2: Written Answers | Done |
| Assignment 3: Project Write-up | Done |

---

## Requirements

- Python 3.x
- Required Python libraries:

```bash
pip install requests matplotlib
```

**Note:** Q3 uses only Python standard library modules. No additional packages are required.

---

# Assignment 1: Python Programming Tasks

## Q1: Books API to SQLite

### Description

This program fetches programming-related books from the Open Library API and stores their information in an SQLite database.

The program stores:
- Book Title
- Author Name
- First Publication Year

### How to Run

```bash
python assignment-1/q1_books_api.py
```

### How It Works

- `fetch_books()`: Sends a GET request to the Open Library API and retrieves book information in JSON format.
- `save_books()`: Creates an SQLite table and inserts book details into the database.
- `show_books()`: Retrieves stored book records and displays them in the terminal.

### Error Handling

- API request failures are handled using `requests.RequestException`.
- Invalid JSON responses are handled using `ValueError`.
- Database errors are handled using `sqlite3.Error`.
- The program displays an error message if an API or database operation fails.

### Assumptions

1. The `subjects/programming` endpoint is used because the assignment focuses on programming-related books.
2. Only the first author is stored when a book has multiple authors.
3. If the publication year is missing, `NULL` is stored in the database.
4. Duplicate books are avoided using a `UNIQUE` constraint on the book key and `INSERT OR IGNORE`.
5. Book information is stored as returned by the API without manually modifying the source data.

---

## Q2: Student Scores Average and Bar Chart

### Description

This program fetches student scores from a public JSON file hosted on GitHub, calculates the average score, and displays individual student scores using a Matplotlib bar chart.

### Data Source

Since a public student scores API was not available, I created a JSON file containing sample student records and hosted it on GitHub.

### How to Run

Install the required libraries:

```bash
pip install requests matplotlib
```

Run the program from the repository root directory:

```bash
python assignment-1/q2_scores_chart.py
```

### Output

The program displays:

- Total number of students.
- Average student score.
- Bar chart showing individual student scores.
- A horizontal dashed line representing the average score.

The generated chart is saved at:

`assignment-1/scores_chart.png`

### Assumptions

1. The JSON response contains a list of student records.
2. Every student has a `name` and `score` field.
3. Scores are numeric values between 0 and 100.
4. The chart is saved inside the `assignment-1` directory when the program is executed from the repository root.

---

## Q3: CSV Import to SQLite

### Description

This Python program reads user names and email addresses from a CSV file and stores them in an SQLite database.

### CSV File Format

The CSV file must contain the following column headers:

```csv
name,email
Neha,neha@example.com
Sumit,sumit@example.com
Rahul,rahul@example.com
```

The program uses these headers to identify the name and email fields.

### Features

**1. Duplicate Email Handling**

- The email column has a `UNIQUE` constraint.
- `INSERT OR IGNORE` prevents duplicate email records from being inserted.
- Existing email addresses are skipped.

**2. Empty Row Handling**

- Rows with missing names or email addresses are skipped.

**3. Basic Email Validation**

- The program checks whether an email address contains the `@` symbol.
- Rows without `@` are skipped.

**4. Database Storage**

- The database file `users.db` is created in the same directory as `q3_csv_import.py`.
- The CSV file `users.csv` is also read from the same directory.

### How to Run

```bash
python assignment-1/q3_csv_import.py
```

### Output and Import Summary

The program displays:

- Stored user records.
- Total CSV Rows.
- Inserted Users.
- Skipped Users.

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

## Q4: Most Complex Python Code

### Source Code

[View Q4 – CSV Import to SQLite](https://github.com/MrSumitbhoi1307/accuknox-assignment/blob/main/assignment-1/q3_csv_import.py)

### Description

I selected this implementation because it involves multiple data validation and database handling operations.

The program includes:

- **Data Validation:** Checks for empty names, empty email addresses, and basic email validity using the `@` symbol.
- **Duplicate Handling:** Uses a `UNIQUE` constraint and `INSERT OR IGNORE` to prevent duplicate email records.
- **CSV Header Handling:** Identified and corrected an issue related to CSV column headers to ensure the correct fields are read and processed.

This implementation demonstrates my understanding of Python file handling, CSV processing, input validation, and SQLite database operations.

---

## Q5: Most Complex Database Code

### Source Code

[View Q5 – Order Controller](https://github.com/MrSumitbhoi1307/ShivSamarth/blob/main/backend/controllers/orderController.js)

### Description

I selected this implementation because it demonstrates database operations involving multiple MongoDB collections and Mongoose references.

The order workflow involves:

- **Database Relationships:** Uses Mongoose references to connect related collections.
- **Order Processing:** Handles the order creation workflow using related database records.
- **Stock Management:** Updates product stock as part of order processing.
- **Cart Management:** Clears the user's cart after successful order processing.
- **Data Population:** Uses Mongoose `populate()` to retrieve related document information.

This implementation demonstrates my understanding of MongoDB, Mongoose schemas, database relationships, and backend order management workflows.

---

# Assignment 2: Written Answers

**Status:** Done

The written answers cover:

- Self-rating in AI, LLM, ML, and Deep Learning.
- Key architectural components of an LLM-based chatbot.
- Vector databases and my choice for a hypothetical problem.

**Answers:** [View Assignment 2 – Written Answers](assignment-2/answers.md)

---

# Assignment 3: Project Write-up

**Status:** Done

### Project: DevFlow AI

DevFlow AI is a full-stack AI-powered developer workflow platform for project and issue tracking.

It includes JWT authentication, role-based access, and Gemini AI integration for code reviews and bug analysis.

**Write-up:** [View Assignment 3 – Project Write-up](assignment-3/project.md)

**GitHub:** https://github.com/MrSumitBhoi1307/DevFlow-AI

**Live Demo:** https://dev-flow-ai-pi.vercel.app/

---

## Note on My Background

I have primarily worked with JavaScript and the MERN stack. During this assignment, I learned and applied Python concepts, including:

- Python fundamentals.
- API integration using Requests.
- JSON data handling.
- SQLite database operations.
- CSV file processing.
- Error handling.
- Data visualization using Matplotlib.

This assignment helped me gain practical experience with Python programming and database operations while expanding my technical knowledge beyond the MERN stack.

---

## Conclusion

Through this assignment, I gained practical experience in working with external APIs, processing structured data, managing SQLite databases, importing CSV files, and implementing database operations using MongoDB and Mongoose.

I also explored LLM architecture, RAG concepts, and vector databases.

I look forward to applying these concepts to more advanced programming and security-related tasks.