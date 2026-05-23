# ============================================
# SQLite Using Python
# Shop Management System
# ============================================

import sqlite3
from datetime import date, datetime

# ============================================
# 1. CONNECTION & CURSOR SETUP
# ============================================

def get_connection():
    """Create and return a database connection"""
    conn = sqlite3.connect("shop.db")           # Creates file if not exists
    conn.row_factory = sqlite3.Row              # Access columns by name
    return conn

# ============================================
# 2. CREATE TABLES
# ============================================

def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.executescript("""

        CREATE TABLE IF NOT EXISTS categories (
            category_id   INTEGER PRIMARY KEY AUTOINCREMENT,
            category_name TEXT    NOT NULL UNIQUE,
            description   TEXT
        );

        CREATE TABLE IF NOT EXISTS products (
            product_id    INTEGER PRIMARY KEY AUTOINCREMENT,
            product_name  TEXT    NOT NULL,
            category_id   INTEGER,
            price         REAL    NOT NULL CHECK (price > 0),
            stock         INTEGER DEFAULT 0 CHECK (stock >= 0),
            added_date    TEXT    DEFAULT CURRENT_DATE,
            FOREIGN KEY (category_id) REFERENCES categories(category_id)
        );

        CREATE TABLE IF NOT EXISTS customers (
            customer_id   INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT    NOT NULL,
            email         TEXT    UNIQUE,
            phone         TEXT,
            city          TEXT,
            join_date     TEXT    DEFAULT CURRENT_DATE
        );

        CREATE TABLE IF NOT EXISTS orders (
            order_id      INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id   INTEGER NOT NULL,
            order_date    TEXT    DEFAULT CURRENT_DATE,
            total_amount  REAL    DEFAULT 0,
            status        TEXT    DEFAULT 'Pending',
            FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
        );

        CREATE TABLE IF NOT EXISTS order_items (
            item_id       INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id      INTEGER NOT NULL,
            product_id    INTEGER NOT NULL,
            quantity      INTEGER NOT NULL CHECK (quantity > 0),
            unit_price    REAL    NOT NULL,
            FOREIGN KEY (order_id)   REFERENCES orders(order_id),
            FOREIGN KEY (product_id) REFERENCES products(product_id)
        );

    """)

    conn.commit()
    conn.close()
    print("✅ Tables created successfully!")

# ============================================
# 3. INSERT DATA - Categories & Products
# ============================================

def insert_categories():
    conn = get_connection()
    cursor = conn.cursor()

    categories = [
        ("Electronics",  "Gadgets and devices"),
        ("Clothing",     "Apparel and accessories"),
        ("Groceries",    "Food and beverages"),
        ("Books",        "Educational and fiction"),
        ("Sports",       "Sports equipment"),
    ]

    cursor.executemany(
        "INSERT OR IGNORE INTO categories (category_name, description) VALUES (?, ?)",
        categories
    )

    conn.commit()
    conn.close()
    print(f"✅ {len(categories)} Categories inserted!")


def insert_products():
    conn = get_connection()
    cursor = conn.cursor()

    products = [
        ("iPhone 15",        1, 99999, 50),
        ("Samsung TV 55\"",  1, 55000, 30),
        ("Laptop Dell",      1, 75000, 25),
        ("Wireless Earbuds", 1, 3999,  100),
        ("T-Shirt Blue",     2, 599,   200),
        ("Jeans Slim Fit",   2, 1499,  150),
        ("Winter Jacket",    2, 3999,  80),
        ("Rice 5kg",         3, 299,   500),
        ("Olive Oil 1L",     3, 499,   300),
        ("Python Book",      4, 799,   60),
        ("Data Science Book",4, 999,   45),
        ("Cricket Bat",      5, 1299,  70),
        ("Football",         5, 899,   90),
    ]

    cursor.executemany("""
        INSERT INTO products (product_name, category_id, price, stock)
        VALUES (?, ?, ?, ?)
    """, products)

    conn.commit()
    conn.close()
    print(f"✅ {len(products)} Products inserted!")


def insert_customers():
    conn = get_connection()
    cursor = conn.cursor()

    customers = [
        ("Alice",   "alice@mail.com",  "9990001111", "New York"),
        ("Bob",     "bob@mail.com",    "9990002222", "Chicago"),
        ("Carol",   "carol@mail.com",  "9990003333", "Boston"),
        ("David",   "david@mail.com",  "9990004444", "Dallas"),
        ("Eve",     "eve@mail.com",    "9990005555", "Miami"),
        ("Frank",   "frank@mail.com",  "9990006666", "Houston"),
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO customers
        (customer_name, email, phone, city)
        VALUES (?, ?, ?, ?)
    """, customers)

    conn.commit()
    conn.close()
    print(f"✅ {len(customers)} Customers inserted!")

# ============================================
# 4. PLACE AN ORDER (Transaction)
# ============================================

def place_order(customer_id, items):
    """
    items = [(product_id, quantity), ...]
    """
    conn = get_connection()
    cursor = conn.cursor()

    try:
        # Start transaction
        cursor.execute("""
            INSERT INTO orders (customer_id, status)
            VALUES (?, 'Pending')
        """, (customer_id,))

        order_id     = cursor.lastrowid
        total_amount = 0

        for product_id, quantity in items:

            # Fetch product price and stock
            cursor.execute("""
                SELECT product_name, price, stock
                FROM products
                WHERE product_id = ?
            """, (product_id,))

            product = cursor.fetchone()

            if not product:
                raise Exception(f"❌ Product ID {product_id} not found!")

            if product["stock"] < quantity:
                raise Exception(
                    f"❌ Not enough stock for {product['product_name']}!"
                    f" Available: {product['stock']}, Requested: {quantity}"
                )

            unit_price    = product["price"]
            total_amount += unit_price * quantity

            # Insert order item
            cursor.execute("""
                INSERT INTO order_items
                (order_id, product_id, quantity, unit_price)
                VALUES (?, ?, ?, ?)
            """, (order_id, product_id, quantity, unit_price))

            # Reduce stock
            cursor.execute("""
                UPDATE products
                SET stock = stock - ?
                WHERE product_id = ?
            """, (quantity, product_id))

        # Update total amount in order
        cursor.execute("""
            UPDATE orders
            SET total_amount = ?,
                status       = 'Confirmed'
            WHERE order_id = ?
        """, (total_amount, order_id))

        conn.commit()
        print(f"✅ Order #{order_id} placed! Total: ₹{total_amount:.2f}")
        return order_id

    except Exception as e:
        conn.rollback()                         # Undo everything on error
        print(f"❌ Order failed: {e}")
        return None

    finally:
        conn.close()

# ============================================
# 5. READ / FETCH DATA
# ============================================

def get_all_products():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT p.product_id,
               p.product_name,
               c.category_name,
               p.price,
               p.stock
        FROM products p
        JOIN categories c ON p.category_id = c.category_id
        ORDER BY c.category_name, p.price DESC
    """)

    products = cursor.fetchall()
    conn.close()

    print("\n📦 ALL PRODUCTS")
    print("-" * 65)
    print(f"{'ID':<5} {'Name':<25} {'Category':<15} {'Price':>10} {'Stock':>7}")
    print("-" * 65)
    for p in products:
        print(f"{p['product_id']:<5} {p['product_name']:<25} "
              f"{p['category_name']:<15} ₹{p['price']:>9.2f} {p['stock']:>7}")
    print("-" * 65)


def get_customer_orders(customer_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT o.order_id,
               o.order_date,
               o.status,
               o.total_amount,
               COUNT(oi.item_id) AS total_items
        FROM orders o
        JOIN order_items oi ON o.order_id = oi.order_id
        WHERE o.customer_id = ?
        GROUP BY o.order_id
        ORDER BY o.order_date DESC
    """, (customer_id,))

    orders = cursor.fetchall()

    cursor.execute(
        "SELECT customer_name FROM customers WHERE customer_id = ?",
        (customer_id,)
    )
    customer = cursor.fetchone()
    conn.close()

    print(f"\n🛒 ORDERS FOR: {customer['customer_name']}")
    print("-" * 60)
    for o in orders:
        print(f"Order #{o['order_id']} | Date: {o['order_date']} | "
              f"Items: {o['total_items']} | "
              f"Total: ₹{o['total_amount']:.2f} | Status: {o['status']}")
    print("-" * 60)


def get_order_details(order_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT oi.item_id,
               p.product_name,
               oi.quantity,
               oi.unit_price,
               (oi.quantity * oi.unit_price) AS subtotal
        FROM order_items oi
        JOIN products p ON oi.product_id = p.product_id
        WHERE oi.order_id = ?
    """, (order_id,))

    items = cursor.fetchall()
    conn.close()

    print(f"\n🧾 ORDER #{order_id} DETAILS")
    print("-" * 60)
    print(f"{'Product':<25} {'Qty':>5} {'Price':>10} {'Subtotal':>12}")
    print("-" * 60)
    total = 0
    for item in items:
        print(f"{item['product_name']:<25} {item['quantity']:>5} "
              f"₹{item['unit_price']:>9.2f} ₹{item['subtotal']:>11.2f}")
        total += item["subtotal"]
    print("-" * 60)
    print(f"{'TOTAL':>43} ₹{total:>11.2f}")
    print("-" * 60)

# ============================================
# 6. UPDATE DATA
# ============================================

def update_product_price(product_id, new_price):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE products SET price = ?
        WHERE product_id = ?
    """, (new_price, product_id))

    if cursor.rowcount == 0:
        print(f"❌ Product ID {product_id} not found!")
    else:
        print(f"✅ Price updated to ₹{new_price} for Product ID {product_id}")

    conn.commit()
    conn.close()


def update_order_status(order_id, new_status):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE orders SET status = ?
        WHERE order_id = ?
    """, (new_status, order_id))

    conn.commit()
    conn.close()
    print(f"✅ Order #{order_id} status updated to '{new_status}'")

# ============================================
# 7. DELETE DATA
# ============================================

def delete_product(product_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM products WHERE product_id = ?",
        (product_id,)
    )

    if cursor.rowcount == 0:
        print(f"❌ Product ID {product_id} not found!")
    else:
        print(f"✅ Product ID {product_id} deleted!")

    conn.commit()
    conn.close()

# ============================================
# 8. SEARCH & FILTER
# ============================================

def search_products(keyword):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT p.product_name, c.category_name, p.price, p.stock
        FROM products p
        JOIN categories c ON p.category_id = c.category_id
        WHERE p.product_name LIKE ?
        OR    c.category_name LIKE ?
    """, (f"%{keyword}%", f"%{keyword}%"))

    results = cursor.fetchall()
    conn.close()

    print(f"\n🔍 Search Results for '{keyword}':")
    print("-" * 55)
    for r in results:
        print(f"  {r['product_name']:<25} | {r['category_name']:<12} "
              f"| ₹{r['price']:>8.2f} | Stock: {r['stock']}")
    print("-" * 55)


def get_low_stock_products(threshold=30):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT product_name, stock, price
        FROM products
        WHERE stock < ?
        ORDER BY stock ASC
    """, (threshold,))

    products = cursor.fetchall()
    conn.close()

    print(f"\n⚠️  LOW STOCK PRODUCTS (Below {threshold})")
    print("-" * 45)
    for p in products:
        print(f"  {p['product_name']:<25} | Stock: {p['stock']:>4} "
              f"| ₹{p['price']:.2f}")
    print("-" * 45)

# ============================================
# 9. AGGREGATE REPORTS
# ============================================

def sales_report():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT c.category_name,
               COUNT(DISTINCT o.order_id)   AS total_orders,
               SUM(oi.quantity)             AS units_sold,
               SUM(oi.quantity*oi.unit_price) AS revenue
        FROM order_items oi
        JOIN products  p ON oi.product_id    = p.product_id
        JOIN categories c ON p.category_id  = c.category_id
        JOIN orders    o ON oi.order_id      = o.order_id
        WHERE o.status = 'Confirmed'
        GROUP BY c.category_name
        ORDER BY revenue DESC
    """)

    report = cursor.fetchall()
    conn.close()

    print("\n📊 SALES REPORT BY CATEGORY")
    print("-" * 60)
    print(f"{'Category':<15} {'Orders':>8} {'Units':>8} {'Revenue':>15}")
    print("-" * 60)
    for r in report:
        print(f"{r['category_name']:<15} {r['total_orders']:>8} "
              f"{r['units_sold']:>8} ₹{r['revenue']:>14.2f}")
    print("-" * 60)


def top_customers():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT c.customer_name,
               c.city,
               COUNT(o.order_id)    AS total_orders,
               SUM(o.total_amount)  AS total_spent
        FROM customers c
        JOIN orders o ON c.customer_id = o.customer_id
        WHERE o.status = 'Confirmed'
        GROUP BY c.customer_id
        ORDER BY total_spent DESC
        LIMIT 5
    """)

    customers = cursor.fetchall()
    conn.close()

    print("\n🏆 TOP CUSTOMERS")
    print("-" * 55)
    print(f"{'Name':<15} {'City':<12} {'Orders':>8} {'Spent':>15}")
    print("-" * 55)
    for c in customers:
        print(f"{c['customer_name']:<15} {c['city']:<12} "
              f"{c['total_orders']:>8} ₹{c['total_spent']:>14.2f}")
    print("-" * 55)

# ============================================
# 10. MAIN - RUN EVERYTHING
# ============================================

if __name__ == "__main__":

    print("=" * 55)
    print("       🛒 SHOP MANAGEMENT SYSTEM - SQLite")
    print("=" * 55)

    # Setup
    create_tables()
    insert_categories()
    insert_products()
    insert_customers()

    # Place Orders
    print("\n📦 PLACING ORDERS...")
    place_order(1, [(1, 1), (4, 2)])            # Alice buys iPhone + Earbuds
    place_order(2, [(5, 3), (6, 2)])            # Bob   buys T-shirts + Jeans
    place_order(3, [(10, 1),(11, 1)])            # Carol buys Books
    place_order(4, [(3, 1), (12, 1)])            # David buys Laptop + Cricket Bat
    place_order(1, [(8, 5), (9, 2)])             # Alice buys Groceries

    # Read Data
    get_all_products()
    get_customer_orders(1)
    get_order_details(1)

    # Update
    print("\n✏️  UPDATES...")
    update_product_price(1, 95999)
    update_order_status(2, "Delivered")

    # Search
    search_products("book")
    get_low_stock_products(50)

    # Reports
    sales_report()
    top_customers()

    print("\n✅ All operations completed successfully!")