
"""
Books API Project
Fetch programming books from Open Library API,
store them in SQLite database, and display records.
"""

import requests
import sqlite3
import sys

URL = "https://openlibrary.org/subjects/programming.json?limit=10"
DB_NAME = "books.db"



def fetch_books():

    try:
        response = requests.get(URL, timeout=10)
        response.raise_for_status()

        data = response.json()
        books = data.get("works", [])

        print("Books fetched successfully:", len(books))

        return books

    except requests.RequestException as e:
        print("API failed:", e)
        return None

    except ValueError as e:
        print("Invalid JSON response:", e)
        return None


# 2. Save Books into SQLite Database

def save_books(books):

    conn = None

    try:
        conn = sqlite3.connect(DB_NAME)
        cur = conn.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                book_key TEXT UNIQUE,
                title TEXT,
                author TEXT,
                year INTEGER
            )
        """)

        for book in books:

            book_key = book.get("key", "")
            title = book.get("title", "Unknown")

            authors = book.get("authors", [])
            author = authors[0].get("name", "Unknown") if authors else "Unknown"

            year = book.get("first_publish_year")

            cur.execute("""
                INSERT OR IGNORE INTO books
                (book_key, title, author, year)
                VALUES (?, ?, ?, ?)
            """, (book_key, title, author, year))

        conn.commit()

        print("Books saved successfully!")

    except sqlite3.Error as e:
        print("Database error:", e)
        raise

    finally:
        if conn:
            conn.close()

def show_books():

    conn = sqlite3.connect(DB_NAME)

    try:
        cur = conn.cursor()

        cur.execute("""
            SELECT title, author, year
            FROM books
        """)

        rows = cur.fetchall()

        print("\n========== BOOK RECORDS ==========")

        for title, author, year in rows:

            print("Title:", title)
            print("Author:", author)
            print("Year:", year if year is not None else "Unknown")
            print("---------------------------------")

    finally:
        conn.close()


def main():

    books = fetch_books()

    if books is None:
        print("Program stopped because API failed.")
        sys.exit(1)

    try:
        save_books(books)
        show_books()

    except sqlite3.Error:
        print("Program stopped due to database error.")
        sys.exit(1)


if __name__ == "__main__":
    main()
