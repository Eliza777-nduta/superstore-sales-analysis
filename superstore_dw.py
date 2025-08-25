import pandas as pd
import sqlite3

# Load dataset
df = pd.read_csv("Superstore.csv", encoding='latin1')

# Connect to SQLite
conn = sqlite3.connect("superstore_dw.db")
cur = conn.cursor()

# Drop old tables if exist
cur.executescript("""
DROP TABLE IF EXISTS sales;
DROP TABLE IF EXISTS customers;
DROP TABLE IF EXISTS products;
DROP TABLE IF EXISTS dates;

CREATE TABLE customers (
    customer_id TEXT PRIMARY KEY,
    name TEXT,
    region TEXT,
    segment TEXT
);

CREATE TABLE products (
    product_id TEXT PRIMARY KEY,
    product_name TEXT,
    category TEXT,
    sub_category TEXT
);

CREATE TABLE dates (
    date_id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    year INTEGER,
    month INTEGER,
    day INTEGER
);

CREATE TABLE sales (
    sale_id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id TEXT,
    customer_id TEXT,
    product_id TEXT,
    date_id INTEGER,
    sales REAL,
    quantity INTEGER,
    discount REAL,
    profit REAL,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id),
    FOREIGN KEY (date_id) REFERENCES dates(date_id)
);
""")


# Insert customers (ensure unique customer_id)
customers = df[['Customer ID','Customer Name','Region','Segment']].drop_duplicates(subset=['Customer ID'])
customers = customers.rename(columns={'Customer ID':'customer_id','Customer Name':'name'})
customers.to_sql("customers", conn, if_exists="append", index=False)


# Insert products (ensure unique product_id)
products = df[['Product ID','Product Name','Category','Sub-Category']] \
              .drop_duplicates(subset=['Product ID'])
products = products.rename(columns={
    'Product ID':'product_id',
    'Product Name':'product_name',
    'Sub-Category':'sub_category'
})
products.to_sql("products", conn, if_exists="append", index=False)


# Insert dates
dates = pd.to_datetime(df['Order Date'])
dates_df = pd.DataFrame({
    'date': dates.dt.strftime("%Y-%m-%d"),
    'year': dates.dt.year,
    'month': dates.dt.month,
    'day': dates.dt.day
}).drop_duplicates()
dates_df.to_sql("dates", conn, if_exists="append", index=False)

# Insert sales fact table
for _, row in df.iterrows():
    # Get IDs
    date_id = cur.execute("SELECT date_id FROM dates WHERE date=?", (pd.to_datetime(row['Order Date']).strftime("%Y-%m-%d"),)).fetchone()[0]
    
    cur.execute("""
        INSERT INTO sales (order_id, customer_id, product_id, date_id, sales, quantity, discount, profit)
        VALUES (?,?,?,?,?,?,?,?)
    """, (
        row['Order ID'],
        row['Customer ID'],
        row['Product ID'],
        date_id,
        row['Sales'],
        row['Quantity'],
        row['Discount'],
        row['Profit']
    ))

conn.commit()
conn.close()
print("✅ Superstore Data Warehouse built successfully!")

