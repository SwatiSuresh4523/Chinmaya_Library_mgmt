import sqlite3

# ✅ Connect to your database file
conn = sqlite3.connect("library.db")  # Make sure the path is correct
cursor = conn.cursor()

# ✅ Check if 'joining_date' column is already present
cursor.execute("PRAGMA table_info(teachers)")
columns = [col[1] for col in cursor.fetchall()]

if 'joining_date' not in columns:
    # ✅ Add 'joining_date' column
    cursor.execute("ALTER TABLE teachers ADD COLUMN joining_date TEXT")
    print("✅ 'joining_date' column added.")
else:
    print("ℹ️ 'joining_date' column already exists.")

# ✅ Commit and close the connection
conn.commit()
conn.close()
