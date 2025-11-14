# database.py
import sqlite3

DB_NAME = 'jobs.db'

def init_db():
    """Creates the 'jobs' table if it doesn't exist."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    # UNIQUE(link) ensures we never add the same job twice.
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS jobs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        company TEXT,
        link TEXT NOT NULL UNIQUE,
        scraped_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')
    conn.commit()
    conn.close()

def add_job(title, company, link):
    """Adds a new job to the database. Ignores duplicates."""
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    
    try:
        # 'INSERT OR IGNORE' is the key. If the 'UNIQUE' constraint
        # on the 'link' column fails, it just skips the insert.
        cursor.execute('''
        INSERT OR IGNORE INTO jobs (title, company, link)
        VALUES (?, ?, ?)
        ''', (title, company, link))
        
        conn.commit()
        
    except sqlite3.Error as e:
        print(f"Database error: {e}")
    finally:
        conn.close()

def get_all_jobs():
    """Fetches all jobs from the database, newest first."""
    conn = sqlite3.connect(DB_NAME)
    # conn.row_factory makes the data act like a dictionary
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    jobs = cursor.execute('SELECT * FROM jobs ORDER BY scraped_at DESC').fetchall()
    
    conn.close()
    return jobs