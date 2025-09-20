import sqlite3

DB_NAME = "reports.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    # Create table if it doesn't exist
    c.execute('''
        CREATE TABLE IF NOT EXISTS reports (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            query TEXT,
            summary TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    # Check if 'urls' column exists, add if missing
    c.execute("PRAGMA table_info(reports)")
    columns = [info[1] for info in c.fetchall()]
    if "urls" not in columns:
        c.execute("ALTER TABLE reports ADD COLUMN urls TEXT")
        print("Added 'urls' column to reports table.")

    conn.commit()
    conn.close()


def save_report(query, summary, urls):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('''
        INSERT INTO reports (query, summary, urls) VALUES (?, ?, ?)
    ''', (query, summary, urls))
    conn.commit()
    conn.close()


def get_reports():
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    c.execute('SELECT query, summary, urls, created_at FROM reports ORDER BY id ASC')
    reports = c.fetchall()
    conn.close()
    return reports
