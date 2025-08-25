import sqlite3
import pandas as pd

# Connect to the data warehouse
def get_connection():
    return sqlite3.connect("superstore_dw.db")

# Utility function to run a query and return a DataFrame
def run_query(query, params=None):
    conn = get_connection()
    df = pd.read_sql(query, conn, params=params)
    conn.close()
    return df

# === Example Queries ===

# 1. Total sales per region
def total_sales_per_region():
    query = """
    SELECT c.region, SUM(s.sales) AS total_sales
    FROM sales s
    JOIN customers c ON s.customer_id = c.customer_id
    GROUP BY c.region
    ORDER BY total_sales DESC;
    """
    return run_query(query)
#2. Sales by category
def sales_by_category():
    query = """
    SELECT p.category, SUM(s.sales) AS total_sales
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    GROUP BY p.category
    ORDER BY total_sales DESC;
    """
    return run_query(query)

# 3. Top 5 products by profit
def top_products_by_profit():
    query = """
    SELECT p.product_name, SUM(s.profit) AS total_profit
    FROM sales s
    JOIN products p ON s.product_id = p.product_id
    GROUP BY p.product_name
    ORDER BY total_profit DESC
    LIMIT 5;
    """
    return run_query(query)

# 3. Monthly sales trend
def monthly_sales_trend():
    query = """
    SELECT d.year, d.month, SUM(s.sales) AS monthly_sales
    FROM sales s
    JOIN dates d ON s.date_id = d.date_id
    GROUP BY d.year, d.month
    ORDER BY d.year, d.month;
    """
    return run_query(query)

# 4. Customer segment performance
def sales_by_segment():
    query = """
    SELECT c.segment, SUM(s.sales) AS total_sales, SUM(s.profit) AS total_profit
    FROM sales s
    JOIN customers c ON s.customer_id = c.customer_id
    GROUP BY c.segment
    ORDER BY total_sales DESC;
    """
    return run_query(query)

# 5. Discount impact on profit
def discount_vs_profit():
    query = """
    SELECT s.discount, AVG(s.profit) AS avg_profit
    FROM sales s
    GROUP BY s.discount
    ORDER BY s.discount;
    """
    return run_query(query)

# === Run queries and show results ===
if __name__ == "__main__":
    print("=== Total Sales per Region ===")
    print(total_sales_per_region(), "\n")

    print("=== Sales by Category ===")
    print(sales_by_category(), "\n")

    print("=== Top 5 Products by Profit ===")
    print(top_products_by_profit(), "\n")

    print("=== Monthly Sales Trend ===")
    print(monthly_sales_trend(), "\n")

    print("=== Sales by Customer Segment ===")
    print(sales_by_segment(), "\n")

    print("=== Discount vs Profit ===")
    print(discount_vs_profit(), "\n")

   # ---- EXPORT TO CSV ----
    df = total_sales_per_region()
    df.to_csv("total_sales_per_region.csv", index=False)
    print("Exported total_sales_per_region.csv")

    df = sales_by_category()
    df.to_csv("sales_by_category.csv", index=False)
    print("Exported sales_by_category.csv")

    df = monthly_sales_trend()
    df.to_csv("monthly_sales_trend.csv", index=False)
    print("Exported monthly_sales_trend.csv")
    
