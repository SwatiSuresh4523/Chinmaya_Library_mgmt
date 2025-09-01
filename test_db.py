import sqlite3

identifier = "your_account_or_accession_no_here".lower()  # 👈 Replace with your test input

conn = sqlite3.connect('library.db')
c = conn.cursor()

# Example: testing for a student
c.execute("SELECT name, class, phone FROM students WHERE LOWER(account) = ? OR LOWER(name) = ?", (identifier, identifier))
result = c.fetchone()
print("Student Result:", result)

# Example: testing for a teacher
c.execute("SELECT name, subject, phone FROM teachers WHERE LOWER(account) = ? OR LOWER(name) = ?", (identifier, identifier))
result = c.fetchone()
print("Teacher Result:", result)

# Example: testing for a book
c.execute("SELECT title, author, publisher FROM books WHERE LOWER(accession_no) = ? OR LOWER(isbn) = ?", (identifier, identifier))
result = c.fetchone()
print("Book Result:", result)

conn.close()
