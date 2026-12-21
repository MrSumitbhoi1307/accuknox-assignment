
"""
CSV Import
Read user data from a CSV file and insert it into a SQLite database.
"""

import csv
import sqlite3
import sys
import os

# Get current file directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CSV_FILE = os.path.join(BASE_DIR, "users.csv")
DB_NAME = os.path.join(BASE_DIR, "users.db")


def read_users():

    try:
        with open(CSV_FILE, newline="", encoding="utf-8-sig") as f:

            reader = csv.DictReader(f, skipinitialspace=True)

            # Normalize CSV column names
            if reader.fieldnames:
                reader.fieldnames = [
                    header.strip().lstrip("\ufeff").lower()
                    for header in reader.fieldnames
                ]

            print("CSV Columns:", reader.fieldnames)

            users = []

            for row in reader:
                users.append(row)

            print("First Row:", users[0] if users else "No data")

            return users

    except FileNotFoundError:
        print("CSV file not found:", CSV_FILE)
        return None

def save_users(users):

    conn = None
    inserted_count = 0
    skipped_count = 0

    try:
        conn = sqlite3.connect(DB_NAME)
        cur = conn.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                email TEXT UNIQUE
            )
        """)

        for user in users:

            name = (user.get("name") or "").strip()
            email = (user.get("email") or "").strip()

            # Skip empty name or email
            if not name or not email:
                skipped_count += 1
                continue

            # Optional email validation
            if "@" not in email:
                skipped_count += 1
                continue

            cur.execute("""
                INSERT OR IGNORE INTO users (name, email)
                VALUES (?, ?)
            """, (name, email))

            if cur.rowcount == 1:
                inserted_count += 1
            else:
                skipped_count += 1

        conn.commit()

        return inserted_count, skipped_count

    finally:
        if conn:
            conn.close()


def show_users():

    conn = sqlite3.connect(DB_NAME)

    try:
        cur = conn.cursor()

        cur.execute("SELECT * FROM users")

        rows = cur.fetchall()

        print("\n========== USER RECORDS ==========")

        for row in rows:
            print("ID:", row[0])
            print("Name:", row[1])
            print("Email:", row[2])
            print("---------------------------------")

    finally:
        conn.close()


def main():

    users = read_users()

    if users is None:
        print("Program stopped because CSV file is missing.")
        sys.exit(1)

    try:
        inserted, skipped = save_users(users)

        show_users()

        print("\n========== IMPORT SUMMARY ==========")
        print("Total CSV Rows:", len(users))
        print("Inserted Users:", inserted)
        print("Skipped Users:", skipped)

    except sqlite3.Error as e:
        print("Database error:", e)
        sys.exit(1)

if __name__ == "__main__":
    main()
