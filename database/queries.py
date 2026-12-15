table_products = """
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        price INTEGER,
        photo TEXT,
        product_id INTEGER NOT NULL
    ) 
"""

insert_product = "INSERT INTO products (name, price, photo, product_id) VALUES (?, ?, ?, ?)"

anketa_products = """
CREATE TABLE IF NOT EXISTS anketa (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    phone TEXT NOT NULL,
    anketa_id INTEGER NOT NULL
)
"""

insert_data_anketa = """
INSERT INTO anketa (name, age, phone, anketa_id)
VALUES (?, ?, ?, ?)
"""

anketa_details = """
CREATE TABLE IF NOT EXISTS anketa_details (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    last_name TEXT,
    something_about_you TEXT,
    phone_region TEXT,
    anketa_id INTEGER NOT NULL
)
"""

insert_anketa_details = """
INSERT INTO anketa_details
(last_name, something_about_you, phone_region, anketa_id)
VALUES (?, ?, ?, ?)
"""

table_products_detail = """
    CREATE TABLE IF NOT EXISTS products_detail (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT,
        description TEXT,
        product_id INTEGER NOT NULL
    )
"""

insert_product_detail = "INSERT INTO products_detail (category, description, product_id) VALUES (?, ?, ?)"


get_products = """
SELECT name, price, description, category, pr.product_id, pr.photo 
FROM products pr
INNER JOIN products_detail prd on pr.product_id = prd.product_id;
"""

update_product = 'UPDATE {table} SET {field} = ? WHERE product_id = ?'

delete_product_detail = """
DELETE FROM products_detail
WHERE product_id = ?
"""

delete_product = """
DELETE FROM products
WHERE product_id = ?
"""