import sqlite3

conn = sqlite3.connect("library.db")
cur = conn.cursor()

# ✅ Check existing columns in 'students'
cur.execute("PRAGMA table_info(students)")
columns = [col[1] for col in cur.fetchall()]
print("Existing columns:", columns)

# ✅ Add missing columns if needed
if 'phone' not in columns:
    cur.execute("ALTER TABLE students ADD COLUMN phone TEXT")
    print("✅ 'phone' column added.")
else:
    print("✅ 'phone' column already exists.")

if 'class' not in columns:
    cur.execute("ALTER TABLE students ADD COLUMN class TEXT")
    print("✅ 'class' column added.")
else:
    print("✅ 'class' column already exists.")

if 'account' not in columns:
    cur.execute("ALTER TABLE students ADD COLUMN account TEXT")
    print("✅ 'account' column added.")
else:
    print("✅ 'account' column already exists.")

conn.commit()
conn.close()
