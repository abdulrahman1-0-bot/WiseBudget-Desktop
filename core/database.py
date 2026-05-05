import sqlite3
from datetime import date


class Database:
    def __init__(self, db_path="expenses.db"):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS expenses (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                date TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            )
        """)

        self.conn.commit()

        if self.get_setting("monthly_limit") is None:
            self.set_setting("monthly_limit", "2500")
        if self.get_setting("language") is None:
            self.set_setting("language", "ar")

    def add_expense(self, title, amount, category, expense_date=None):
        if expense_date is None:
            expense_date = date.today().isoformat()
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT INTO expenses (title, amount, category, date) VALUES (?, ?, ?, ?)",
            (title, amount, category, expense_date)
        )
        self.conn.commit()
        return cursor.lastrowid

    def delete_expense(self, expense_id):
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM expenses WHERE id = ?", (expense_id,))
        self.conn.commit()

    def get_expenses(self, month=None, year=None):
        if month is None:
            month = date.today().month
        if year is None:
            year = date.today().year

        cursor = self.conn.cursor()
        cursor.execute(
            """SELECT * FROM expenses
               WHERE strftime('%m', date) = ? AND strftime('%Y', date) = ?
               ORDER BY date DESC, id DESC""",
            (f"{month:02d}", str(year))
        )
        return [dict(row) for row in cursor.fetchall()]

    def get_setting(self, key):
        cursor = self.conn.cursor()
        cursor.execute("SELECT value FROM settings WHERE key = ?", (key,))
        row = cursor.fetchone()
        return row["value"] if row else None

    def set_setting(self, key, value):
        cursor = self.conn.cursor()
        cursor.execute(
            "INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)",
            (key, str(value))
        )
        self.conn.commit()

    def close(self):
        self.conn.close()
