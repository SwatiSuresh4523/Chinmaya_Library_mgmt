import sqlite3

# Connect to your database
conn = sqlite3.connect("library.db")
cur = conn.cursor()

# Create 'settings' table if it doesn't exist
cur.execute("""
CREATE TABLE IF NOT EXISTS settings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    key TEXT UNIQUE NOT NULL,
    value TEXT
)
""")

# Optional: insert some default settings
cur.execute("INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)", ("theme", "light"))
cur.execute("INSERT OR IGNORE INTO settings (key, value) VALUES (?, ?)", ("library_name", "Chinmaya Smart Library"))

# Save and close
conn.commit()
conn.close()

print("✅ 'settings' table created and default values added!")
