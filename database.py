
import sqlite3

# Function to connect with database
def get_db_connection():

    conn = sqlite3.connect("database/expenses.db")

    # Return rows as dictionary-like objects
    conn.row_factory = sqlite3.Row

    return conn


# Function to create transactions table
def create_table():

    conn = get_db_connection()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            type TEXT NOT NULL,
            date TEXT NOT NULL,
            description TEXT
        )
    """)

    conn.commit()

    conn.close()


if __name__ == "__main__":
    create_table()
    print("Database and table created successfully!")
