# AccuKnox Assignment: AI Security Engineer Trainee

Short one-line intro about this repo (your words).

## Progress

| Task | Status |
|------|--------|
| Assignment 1, Q1: Books API to SQLite | Done |
| Assignment 1, Q2: Scores average and bar chart | In progress |
| Assignment 1, Q3: CSV to SQLite | In progress |
| Assignment 1, Q4 and Q5: Code links | Pending |
| Assignment 2: Written answers | Pending |
| Assignment 3: Project write-up | Pending |

## Requirements

- Python 3.x
- `pip install requests`

## Assignment 1, Q1: Books API to SQLite

**What it does:** (2-3 lines: fetches books from Open Library, stores title/author/year in SQLite, displays them.)

**How to run:**
```
python assignment-1/q1_books_api.py
```

**How it works:** (3-4 lines in your own words: the three functions fetch_books, save_books, show_books and what each does.)

**Error handling:** (API failure, invalid JSON, database errors. What happens in each case.)

## Assumptions

1. (Why you picked the `subjects/programming` endpoint.)
2. Only the first author is stored when a book has multiple authors.
3. If the year is missing, `NULL` is stored.
4. Duplicates are avoided with a `UNIQUE` constraint on the book key and `INSERT OR IGNORE`.
5. Data is stored exactly as the API returns it. For example, one book shows an incorrect publication year (1922) in the source data, and I did not modify it.

## Note on my background

I have mainly worked with JavaScript (MERN stack). I learned Python for this assignment.

## Assumptions

- The JSON response contains a list of students.
- Every student has a `name` and `score` field.
- Scores are numeric values between 0 and 100.
- The chart is saved as `assignment-1/scores_chart.png`.
