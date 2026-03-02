"""Database initialization helper for Agentic_RAG.

Creates an SQLite orders database and populates it with example records.
Run this script once before starting the backend to ensure the data is in place.
"""

import sqlite3

def init_db():
    """Initialize the SQLite database and create orders table"""
    conn = sqlite3.connect("orders.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id INTEGER PRIMARY KEY,
            status TEXT NOT NULL,
            items TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            Expected_delivery_date TIMESTAMP,
            cancellation_status TEXT,
            refund_status TEXT,
            vendor TEXT,
            customer_id INTEGER
        )
    """)
    # Insert sample data
    cursor.execute("""
        INSERT INTO orders (order_id, status, items, Expected_delivery_date, cancellation_status, refund_status, vendor, customer_id)
        VALUES (12345, 'shipped', 'item1, item2', '2024-07-01', 'not cancelled', 'not refunded', 'Vendor A', 1)
    """)
    cursor.execute("""
        INSERT INTO orders (order_id, status, items, Expected_delivery_date, cancellation_status, refund_status, vendor, customer_id)
        VALUES (67890, 'processing', 'item3', '2024-07-05', 'cancelled', 'refunded', 'Vendor B', 2)
    """)
    cursor.execute("""
        INSERT INTO orders (order_id, status, items, Expected_delivery_date, cancellation_status,   refund_status, vendor, customer_id)
        VALUES (54321, 'delivered', 'item4, item5', '2024-06-25', 'not cancelled', 'not refunded', 'Vendor C', 3)
    """)
    cursor.execute("""
        INSERT INTO orders (order_id, status, items, Expected_delivery_date, cancellation_status, refund_status, vendor, customer_id)
        VALUES (98765, 'cancelled', 'item6', '2024-07-10', 'cancelled', 'not refunded', 'Vendor D', 4)
    """)
    cursor.execute("""
        INSERT INTO orders (order_id, status, items, Expected_delivery_date, cancellation_status, refund_status, vendor, customer_id)
        VALUES (11223, 'returned', 'item7', '2024-06-30', 'not cancelled', 'refunded', 'Vendor E', 5)
    """)
    cursor.execute("""
        INSERT INTO orders (order_id, status, items, Expected_delivery_date, cancellation_status, refund_status, vendor, customer_id)
        VALUES (44556, 'shipped', 'item8', '2024-07-03', 'not cancelled', 'not refunded', 'Vendor F', 6)
    """)
    cursor.execute("""
        INSERT INTO orders (order_id, status, items, Expected_delivery_date, cancellation_status, refund_status, vendor, customer_id)
        VALUES (77889, 'processing', 'item9', '2024-07-08', 'not cancelled', 'not refunded', 'Vendor G', 7)
    """)
    cursor.execute("""
        INSERT INTO orders (order_id, status, items, Expected_delivery_date, cancellation_status, refund_status, vendor, customer_id)
        VALUES (33445, 'delivered', 'item10', '2024-06-28', 'not cancelled', 'not refunded', 'Vendor H', 8)
    """)
    conn.commit()
    conn.close()
    print("Database initialized and sample data inserted.")

init_db()