import csv
import sqlite3

CSV_FILE = 'users.csv'
DB_FILE = 'users_simple.db'

def create_table(connection):
    connection.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)

def import_users(connection):
    with open(CSV_FILE, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            name = row["name"].strip()
            email = row["email"].strip().lower()

            if name == "" or "@" not in email:
                print('Skipping invalid row - ', row)
                continue

            connection.execute(
                "INSERT OR IGNORE INTO users (name, email) VALUES (?,?)",
                (name, email),
            )

def show_users(connection):
    print("\nUsers:")
    for user in connection.execute("SELECT id, name, email from users"):
        print(user)

def main():
    connection = sqlite3.connect(DB_FILE)

    try:
        create_table(connection)
        import_users(connection)
        connection.commit()
        show_users(connection)
    except FileNotFoundError:
        print("csv file not found", CSV_FILE)
    finally:
        connection.close()

if __name__ == "__main__":
    main()
