import sqlite3

DB_PATH = "library.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    # -----------------------------
    # BOOKS TABLE
    # -----------------------------
    cur.execute("""
    CREATE TABLE IF NOT EXISTS books (
        accession_no TEXT PRIMARY KEY,
        isbn TEXT,
        title TEXT NOT NULL,
        author TEXT,
        publisher TEXT,
        year TEXT,
        category TEXT,
        status TEXT DEFAULT 'Available',
        added_on TEXT DEFAULT (DATE('now'))
    )
    """)

    # -----------------------------
    # STUDENTS TABLE
    # -----------------------------
    cur.execute("""
    CREATE TABLE IF NOT EXISTS students (
        account_no TEXT PRIMARY KEY,
        student_id TEXT UNIQUE,
        name TEXT NOT NULL,
        class TEXT,
        section TEXT,
        phone TEXT,
        remarks TEXT
    )
    """)

    # -----------------------------
    # TEACHERS TABLE
    # -----------------------------
    cur.execute("""
    CREATE TABLE IF NOT EXISTS teachers (
        account_no TEXT PRIMARY KEY,
        teacher_id TEXT UNIQUE,
        name TEXT NOT NULL,
        subject TEXT,
        phone TEXT,
        remarks TEXT
    )
    """)

    # -----------------------------
    # ISSUE & RETURN TABLE
    # -----------------------------
    cur.execute("""
    CREATE TABLE IF NOT EXISTS issue_return (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        accession_no TEXT NOT NULL,
        account_no TEXT NOT NULL,
        member_type TEXT CHECK(member_type IN ('student','teacher')) NOT NULL,
        issue_date TEXT NOT NULL,
        due_date TEXT,
        return_date TEXT,
        status TEXT DEFAULT 'Issued',
        FOREIGN KEY(accession_no) REFERENCES books(accession_no),
        FOREIGN KEY(account_no) REFERENCES students(account_no)
    )
    """)

    # -----------------------------
    # ASK LIBRARIAN TABLE
    # -----------------------------
    cur.execute("""
    CREATE TABLE IF NOT EXISTS ask_librarian (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        account_no TEXT,
        message TEXT,
        filename TEXT,
        date TEXT DEFAULT (DATETIME('now')),
        status TEXT DEFAULT 'Pending'
    )
    """)

    # -----------------------------
    # USERS TABLE (for login)
    # -----------------------------
    cur.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        username TEXT UNIQUE,
        password TEXT,
        email TEXT,
        phone TEXT,
        account_type TEXT,
        role TEXT DEFAULT 'librarian',
        join_date TEXT DEFAULT (DATE('now')),
        last_activity TEXT
    )
    """)

    # Add default librarian
    cur.execute("INSERT OR IGNORE INTO users (username, password, role, name) VALUES (?, ?, ?, ?)",
                ("Chinmaya", "4523", "librarian", "Admin"))

    # -----------------------------
    # ISSUE / RETURN HISTORY
    # -----------------------------
    cur.execute("""
    CREATE TABLE IF NOT EXISTS issue_return_history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        book_id TEXT,
        user_id TEXT,
        user_type TEXT,
        issue_date TEXT,
        return_date TEXT,
        remarks TEXT
    )
    """)

    conn.commit()
    conn.close()
    print("✅ All tables initialized successfully!")

if __name__ == "__main__":
    init_db()
