import sqlite3

DB_NAME = "sales.db"


def create_tables():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT NOT NULL,
        city TEXT NOT NULL
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY,
        customer_id INTEGER NOT NULL,
        product TEXT NOT NULL,
        amount REAL NOT NULL,
        order_date TEXT NOT NULL,
        FOREIGN KEY (customer_id) REFERENCES customers(id)
    )
    """)

    customers = [
        (1, 'Aarav Sharma', 'aarav.sharma@gmail.com', 'Mumbai'),
        (2, 'Diya Patel', 'diya.patel@gmail.com', 'Delhi'),
        (3, 'Rohan Iyer', 'rohan.iyer@gmail.com', 'Bangalore'),
        (4, 'Meera Nair', 'meera.nair@gmail.com', 'Chennai'),
        (5, 'Kabir Reddy', 'kabir.reddy@gmail.com', 'Hyderabad'),
    ]

    orders = [
        (1, 1, 'Laptop', 67499.00, '2026-01-10'),
        (2, 1, 'Phone', 42999.00, '2026-01-15'),
        (3, 2, 'Tablet', 28999.00, '2026-02-01'),
        (4, 2, 'Laptop', 71999.00, '2026-02-12'),
        (5, 3, 'Phone', 38999.00, '2026-02-18'),
        (6, 3, 'Tablet', 24999.00, '2026-03-02'),
        (7, 4, 'Laptop', 65999.00, '2026-03-07'),
        (8, 4, 'Phone', 45999.00, '2026-03-19'),
        (9, 5, 'Tablet', 31999.00, '2026-04-03'),
        (10, 5, 'Laptop', 75999.00, '2026-04-22'),
    ]

    cursor.executemany(
        "INSERT OR REPLACE INTO customers (id, name, email, city) VALUES (?, ?, ?, ?)",
        customers,
    )

    cursor.executemany(
        "INSERT OR REPLACE INTO orders (id, customer_id, product, amount, order_date) VALUES (?, ?, ?, ?, ?)",
        orders,
    )

    conn.commit()
    conn.close()
    print(f"Database '{DB_NAME}' created and sample data inserted successfully.")


if __name__ == "__main__":
    create_tables()
