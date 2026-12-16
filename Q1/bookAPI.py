import sqlite3

import requests

API_URL = "https://openlibrary.org/search.json?q=python&limit=10"
DB_FILE = "books_simple.db"


def fetch_books():
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()  # stop if the API returned an error
    return response.json()["docs"]


def save_books(connection, books):
    connection.execute("""
        CREATE TABLE IF NOT EXISTS books (
            title TEXT,
            author TEXT,
            year INTEGER,
            UNIQUE (title, author)
        )
    """)

    for book in books:
        title = book.get("title", "Unknown")
        author = ", ".join(book.get("author_name", ["Unknown"]))
        year = book.get("first_publish_year")

        # OR IGNORE skips books that are already saved
        connection.execute(
            "INSERT OR IGNORE INTO books VALUES (?, ?, ?)",
            (title, author, year),
        )

    connection.commit()


def show_books(connection):
    for title, author, year in connection.execute("SELECT * FROM books"):
        print(f"{title} | {author} | {year}")


def main():
    connection = sqlite3.connect(DB_FILE)

    try:
        save_books(connection, fetch_books())
        show_books(connection)
    except requests.RequestException as error:
        print("Could not fetch books:", error)
    finally:
        connection.close()


if __name__ == "__main__":
    main()
