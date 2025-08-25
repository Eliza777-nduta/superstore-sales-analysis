import sqlite3

# Connect to your DW
conn = sqlite3.connect("superstore_dw.db")
cursor = conn.cursor()

# List all tables
print("=== Tables in the warehouse ===")
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()
for t in tables:
    print(t[0])

# Show columns for each table
print("\n=== Columns in each table ===")
for t in tables:
    table_name = t[0]
    print(f"\nTable: {table_name}")
    cursor.execute(f"PRAGMA table_info({table_name});")
    columns = cursor.fetchall()
    for col in columns:
        print(f"  {col[1]} ({col[2]})")

conn.close()
