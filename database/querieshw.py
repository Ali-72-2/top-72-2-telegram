anketa_products = """
    CREATE TABLE IF NOT EXISTS anketa (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        age INTEGER NOT NULL,
        phone TEXT NOT NULL
    )
"""

insert_data_anketa = "INSERT INTO anketa (name, age, phone) VALUES (?, ?, ?)"

