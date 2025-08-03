import sqlite3

def init_db():
    conn = sqlite3.connect("queries.db")
    conn.execute('''CREATE TABLE IF NOT EXISTS logs (
        id INTEGER PRIMARY KEY,
        case_type TEXT,
        case_number TEXT,
        filing_year TEXT,
        response TEXT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
    )''')
    conn.close()

def log_query(case_type, case_number, filing_year, response):
    conn = sqlite3.connect("queries.db")
    conn.execute(
        "INSERT INTO logs (case_type, case_number, filing_year, response) VALUES (?, ?, ?, ?)",
        (case_type, case_number, filing_year, response)
    )
    conn.commit()
    conn.close()

# Call this once when running for the first time
init_db()
