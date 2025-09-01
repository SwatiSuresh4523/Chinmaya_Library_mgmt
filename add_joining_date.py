import sqlite3

# Connect to your DB
conn = sqlite3.connect("library.db")
cursor = conn.cursor()

# Check if 'joining_date' column exists
cursor.execute("PRAGMA table_info(teachers)")
columns = [col[1] for col in cursor.fetchall()]

# If not present, add it
if 'joining_date' not in columns:
    cursor.execute("ALTER TABLE teachers ADD COLUMN joining_date TEXT")
    print("✅ 'joining_date' column added.")
else:
    print("ℹ️ 'joining_date' column already exists.")

conn.commit()
conn.close()
