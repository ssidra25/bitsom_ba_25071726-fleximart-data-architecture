import pandas as pd
import mysql.connector
from sqlalchemy import create_engine
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR,"data")

customers_path = os.path.join(DATA_DIR, "customers_raw.csv")
products_path  = os.path.join(DATA_DIR, "products_raw.csv")
sales_path     = os.path.join(DATA_DIR, "sales_raw.csv")

# -------------------------------
# 1. MySQL Connection
# -------------------------------
# Replace user, password, host, database with your MySQL Workbench credentials
user = 'root'

host = 'localhost'
database = 'fleximart'

# Using SQLAlchemy engine for easy inserts
engine = create_engine(f'mysql+mysqlconnector://{user}:@{host}/{database}')

# -------------------------------
# 2. Extract CSVs
# -------------------------------
customers = pd.read_csv(
    r"C:\Users\Admin\Desktop\Fleximart_Data_Architecture\data\customers_raw.csv"
)
products = pd.read_csv(products_path)
sales = pd.read_csv(
    r"C:\Users\Admin\Desktop\Fleximart_Data_Architecture\data\sales_raw.csv"
)
    


# 3. Transform Customers
# -------------------------------
# Remove duplicates
customers = customers.drop_duplicates(subset=['email'], keep='first')
customers = customers.reset_index(drop=True)
customers['registration_date'] = pd.to_datetime(
    customers['registration_date'],
    format='%Y-%m-%d',
    errors='coerce'
)
customers = customers.dropna(subset=['registration_date'])
sales = sales.dropna(subset=['transaction_date'])
customers['email'] = customers['email'].fillna(
    customers['first_name'].str.lower() +
    '.' +
    customers['last_name'].str.lower() +
    '@unknown.com'
)
customers = customers.drop_duplicates(subset=['email'])
customers.reset_index(drop=True, inplace=True)
customers['phone'] = (
    customers['phone']
    .astype(str)
    .str.replace(r'\D', '', regex=True)
    .str[-10:]
)

customers['phone'] = '+91-' + customers['phone']
print(customers.columns)

# 4. Transform Product
#remove duplicate
products = products.drop_duplicates(subset=['product_id'])

#clean product names
products['product_name'] = products['product_name'].str.strip()

#standardize category names
products['category'] = products['category'].str.strip().str.title()

#handle missing stock 
products['stock_quantity'] = products['stock_quantity'].fillna(0)

#handle missing prices
products['price'] = products.groupby('category')['price'].transform(
    lambda x: x.fillna(x.median())
)
products['price'] = products['price'].fillna(products['price'].median())

#5.Transform Sales
sales = pd.read_csv(sales_path)

# Standardize column names
sales.columns = sales.columns.str.strip().str.lower().str.replace(" ", "_")

# Debug
print("Sales columns:", sales.columns.tolist())

# Remove duplicate transactions
sales = sales.drop_duplicates(subset=['transaction_id'], keep='first')

# Fix date format
sales['transaction_date'] = pd.to_datetime(
    sales['transaction_date'],
    errors='coerce'
)

sales = sales.dropna(subset=['customer_id', 'product_id'])
sales.reset_index(drop=True,inplace=True)

# -------------------------------
# 6. Load to MySQL
# -------------------------------
#Customers
existing_customers = pd.read_sql(
    "SELECT email FROM customers",
    engine
)
customers_to_load = customers[
    ~customers['email'].isin(existing_customers['email'])
]
customers_to_load.to_sql('customers', engine, if_exists='append', index=False)
# Products
products_to_load = products[['product_name','category','price','stock_quantity']]
products_to_load.to_sql('products', engine, if_exists='append', index=False)

# Orders & Order Items
# Generate surrogate keys for orders
sales['total_amount'] = sales['quantity'] * sales['unit_price']
orders = sales.groupby(['customer_id','transaction_date'], as_index=False).agg({'total_amount':'sum'})
orders = orders.rename(columns={'transaction_date':'order_date'})
orders['status'] = 'Completed'

orders_to_load = orders[['customer_id','order_date','total_amount','status']]
orders_to_load.to_sql('orders', engine, if_exists='append', index=False)

orders['order_id'] = range(1, len(orders)+1)

order_items = sales.copy()
order_items = sales.merge(orders[['order_id','customer_id','order_date']],
                                left_on=['customer_id','transaction_date'],
                                right_on=['customer_id','order_date'],
                                how='left')
order_items_to_load = order_items[['order_id','product_id','quantity','unit_price']].copy()

# Calculate subtotal
order_items_to_load['subtotal'] = order_items_to_load['quantity'] * order_items_to_load['unit_price']
order_items_to_load.to_sql('order_items', engine, if_exists='append', index=False)

print("ETL completed successfully!")

# ---- COUNTS FOR REPORT ----

customers_processed = len(customers)
customers_duplicates = customers.duplicated().sum()
customers_missing_email = customers['email'].isna().sum()
customers_loaded = len(customers)

products_processed = len(products)
products_missing_price = products['price'].isna().sum()
products_loaded = len(products)

sales_processed = len(sales)
sales_duplicates = sales.duplicated().sum()
sales_missing_ids = sales[['customer_id','product_id']].isna().any(axis=1).sum()
sales_loaded = len(sales)

print("Customers processed:", customers_processed)
print("Customers duplicates:", customers_duplicates)
print("Customers missing email:", customers_missing_email)
print("Customers loaded:", customers_loaded)

print("Products processed:", products_processed)
print("Products missing price:", products_missing_price)
print("Products loaded:", products_loaded)

print("Sales processed:", sales_processed)
print("Sales duplicates:", sales_duplicates)
print("Sales missing IDs:", sales_missing_ids)
print("Sales loaded:", sales_loaded)
