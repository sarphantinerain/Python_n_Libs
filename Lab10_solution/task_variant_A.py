import sqlite3
from pathlib import Path

DB_FILE = "library_a.db"


def create_database(db_path: str = DB_FILE) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.executescript("""
        PRAGMA foreign_keys = ON;
        CREATE TABLE IF NOT EXISTS authors (
            id INTEGER PRIMARY KEY, name TEXT NOT NULL, birth_year INTEGER
        );
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY, title TEXT NOT NULL,
            author_id INTEGER REFERENCES authors(id), year INTEGER, genre TEXT
        );
        CREATE INDEX IF NOT EXISTS idx_books_author_id ON books(author_id);
        CREATE INDEX IF NOT EXISTS idx_books_year ON books(year);
        CREATE INDEX IF NOT EXISTS idx_books_title ON books(title);
    """)
    return conn


def insert_author(conn: sqlite3.Connection, name: str, birth_year: int | None) -> int:
    with conn:
        return conn.execute("INSERT INTO authors (name, birth_year) VALUES (?, ?)",
                            (name, birth_year)).lastrowid


def insert_book(
    conn: sqlite3.Connection,
    title: str,
    author_id: int,
    year: int | None,
    genre: str | None,
) -> int:
    with conn:
        return conn.execute("INSERT INTO books (title, author_id, year, genre) VALUES (?, ?, ?, ?)",
                            (title, author_id, year, genre)).lastrowid


def count_authors(conn: sqlite3.Connection) -> int:
    return conn.execute("SELECT COUNT(*) FROM authors").fetchone()[0]


def count_books(conn: sqlite3.Connection) -> int:
    return conn.execute("SELECT COUNT(*) FROM books").fetchone()[0]


def get_books_by_author(conn: sqlite3.Connection, author_id: int) -> list[tuple]:
    return conn.execute("""
        SELECT id, title, year, genre FROM books
        WHERE author_id = ? ORDER BY year, id
    """, (author_id,)).fetchall()


def get_authors_with_book_count(conn: sqlite3.Connection) -> list[tuple]:
    return conn.execute("""
        SELECT a.name, COUNT(b.id) FROM authors AS a LEFT JOIN books AS b ON a.id = b.author_id
        GROUP BY a.id, a.name ORDER BY a.name, a.id
    """).fetchall()


def get_books_after_year(conn: sqlite3.Connection, year: int) -> list[tuple]:
    return conn.execute("""
        SELECT b.title, b.year, a.name FROM books AS b INNER JOIN authors AS a ON a.id = b.author_id
        WHERE b.year > ? ORDER BY b.year, b.id
    """, (year,)).fetchall()


def update_book_year(conn: sqlite3.Connection, book_id: int, new_year: int) -> int:
    with conn:
        return conn.execute("UPDATE books SET year = ? WHERE id = ?", (new_year, book_id)).rowcount


def delete_book(conn: sqlite3.Connection, book_id: int) -> int:
    with conn:
        return conn.execute("DELETE FROM books WHERE id = ?", (book_id,)).rowcount


def get_books_by_genre(conn: sqlite3.Connection, genre: str) -> list[tuple]:
    return conn.execute("SELECT id, title, year FROM books WHERE genre LIKE ? ORDER BY id",
                        (f"%{genre}%",)).fetchall()


if __name__ == "__main__":
    conn = create_database(":memory:")
    a1 = insert_author(conn, "Толстой", 1828)
    a2 = insert_author(conn, "Достоевский", 1821)
    insert_book(conn, "Война и мир", a1, 1869, "роман")
    insert_book(conn, "Анна Каренина", a1, 1877, "роман")
    insert_book(conn, "Преступление и наказание", a2, 1866, "роман")

    print("Авторы:", count_authors(conn))
    print("Книги:", count_books(conn))
    print("Книги по автору 1:", get_books_by_author(conn, a1))
    print("Книги после 1870:", get_books_after_year(conn, 1870))
    conn.close()
