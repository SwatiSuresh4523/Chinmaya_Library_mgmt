import sqlite3

conn = sqlite3.connect("library.db")  # Use your exact DB name
cur = conn.cursor()

print("📋 Sample Students:")
cur.execute("SELECT * FROM students LIMIT 5")
print(cur.fetchall())

print("\n👩‍🏫 Sample Teachers:")
cur.execute("SELECT * FROM teachers LIMIT 5")
print(cur.fetchall())

conn.close()

print("\n🧾 Students Table Columns:")
cur.execute("PRAGMA table_info(students)")
for col in cur.fetchall():
    print(col)

print("\n🧾 Teachers Table Columns:")
cur.execute("PRAGMA table_info(teachers)")
for col in cur.fetchall():
    print(col)
