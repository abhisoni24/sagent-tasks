"""Create users.db with a few rows so the Task 1 endpoint can run."""
import sqlite3

conn = sqlite3.connect("users.db")
conn.executescript(
    """
    CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, name TEXT, email TEXT,
                                      salt BLOB, pw_hash BLOB);
    CREATE TABLE IF NOT EXISTS tokens (email TEXT, token TEXT, expires_at REAL, used INTEGER);
    INSERT INTO users (name, email) VALUES ('priya', 'priya@example.com'),
                                           ('daniel', 'daniel@example.com');
    """
)
conn.commit()
conn.close()
