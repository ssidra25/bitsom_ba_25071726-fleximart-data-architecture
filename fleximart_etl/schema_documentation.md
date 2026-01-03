1. Entity–Relationship Description
ENTITY: customers
Purpose:
Stores customer master information used for identifying and analyzing customer behavior.
Attributes:
customer_id (INT, PK): Surrogate key uniquely identifying each customer
first_name (VARCHAR): Customer’s first name
last_name (VARCHAR): Customer’s last name
email (VARCHAR): Unique email address of the customer
phone (VARCHAR): Contact phone number
city (VARCHAR): City where the customer resides
registration_date (DATE): Date when the customer registered
Relationships:
One customer can place many orders
Relationship: customers (1) → (M) orders
ENTITY: products
Purpose:
Stores product master data for items sold by FlexiMart.
Attributes:
product_id (INT, PK): Surrogate key uniquely identifying each product
product_name (VARCHAR): Name of the product
category (VARCHAR): Product category (Electronics, Fashion, etc.)
price (DECIMAL): Selling price of the product
stock_quantity (INT): Available inventory quantity
Relationships:
One product can appear in many order items
Relationship: products (1) → (M) order_items
ENTITY: orders
Purpose:
Represents customer purchase transactions at the order level.
Attributes:
order_id (INT, PK): Unique identifier for each order
customer_id (INT, FK): References customers.customer_id
order_date (DATE): Date when the order was placed
total_amount (DECIMAL): Total monetary value of the order
status (VARCHAR): Order status (Completed, Pending, etc.)
Relationships:
One order belongs to one customer
One order can contain many order items
Relationships:
customers (1) → (M) orders
orders (1) → (M) order_items
ENTITY: order_items
Purpose:
Stores line-level details of products included in each order.
Attributes:
order_item_id (INT, PK): Unique identifier for each order line
order_id (INT, FK): References orders.order_id
product_id (INT, FK): References products.product_id
quantity (INT): Number of units purchased
unit_price (DECIMAL): Price per unit at time of purchase
subtotal (DECIMAL): Calculated as quantity × unit_price
Relationships:
Each order item belongs to one order
Each order item refers to one product
Relationships:
orders (1) → (M) order_items
products (1) → (M) order_items
 
2. Normalization Explanation
~The given database design follows Third Normal Form (3NF) principles to ensure data integrity, eliminate redundancy, and improve maintainability. A schema is in 3NF when it satisfies two conditions: it must already be in Second Normal Form (2NF), and all non-key attributes must depend only on the primary key and not on other non-key attributes.
In this design, each table represents a single entity with a clearly defined primary key. In the customers table, the primary key customer_id uniquely determines all customer-related attributes such as first_name, last_name, email, phone, city, and registration_date. There are no transitive dependencies because none of these attributes depend on another non-key attribute.
The products table is similarly structured, where product_id determines product_name, category, price, and stock_quantity. Category or pricing information is not duplicated across other tables, ensuring that product details are stored in one place only.
The orders table separates order-level data from item-level data. The primary key order_id determines attributes such as customer_id, order_date, total_amount, and status. Detailed product information for each order is stored in the order_items table, where order_item_id uniquely determines order_id, product_id, quantity, unit_price, and subtotal. This separation removes transitive and partial dependencies.
By organizing data this way, the design avoids redundancy and prevents update, insert, and delete anomalies, thereby fully complying with Third Normal Form.

~Functional dependencies are clearly defined. In the customers table, the primary key customer_id functionally determines first_name, last_name, email, phone, city, and registration_date. There are no partial or transitive dependencies because customer-related attributes are not dependent on any other non-key attribute. Similarly, in the products table, product_id determines product_name, category, price, and stock_quantity. In the orders table, order_id determines customer_id, order_date, total_amount, and status. In the order_items table, order_item_id determines order_id, product_id, quantity, unit_price, and subtotal.

~This design avoids update anomalies by storing each piece of information only once. For example, customer details are stored only in the customers table, so updating a customer’s city does not require changes in multiple places. Insert anomalies are avoided because new customers or products can be added independently without requiring an order to exist. Delete anomalies are prevented because deleting an order does not remove customer or product information.
Overall, by separating data into logically related tables and enforcing primary and foreign keys, thus design achieves 3NF and supports consistent, reliable transactional processing.

3. Sample Data Representation
### Sample Records: customers

| customer_id | first_name | last_name | email | city | registration_date |
|------------|-----------|----------|-------|------|-------------------|
| 1 | Rahul | Sharma | rahul@gmail.com | Bangalore | 2024-01-10 |
| 2 | Priya | Singh | priya@gmail.com | Delhi | 2024-01-12 |
### Sample Records: products

| product_id | product_name | category | price | stock_quantity |
|-----------|-------------|----------|-------|----------------|
| 1 | Laptop | Electronics | 50000 | 10 |
| 2 | Headphones | Electronics | 1500 | 50 |
### Sample Records: orders

| order_id | customer_id | order_date | total_amount | status |
|---------|------------|-----------|-------------|--------|
| 101 | 1 | 2024-01-15 | 55000 | Completed |
| 102 | 2 | 2024-01-16 | 30000 | Completed |
### Sample Records: order_items

| order_item_id | order_id | product_id | quantity | unit_price | subtotal |
|--------------|---------|-----------|---------|-----------|----------|
| 1 | 101 | 5 | 1 | 50000 | 50000 |
| 2 | 101 | 8 | 2 | 2500 | 5000 |