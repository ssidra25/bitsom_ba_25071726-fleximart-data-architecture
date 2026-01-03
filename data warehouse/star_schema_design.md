Section 1:Schema overview 
# FlexiMart Star Schema Design

This document outlines the star schema for FlexiMart's sales data warehouse. The schema is designed to support historical sales analysis, product performance evaluation, and customer behavior insights.

## Fact Table: fact_sales

**Grain:** Each row represents one product sold in a specific order line item.  
**Business Process:** Captures all sales transactions within FlexiMart.

**Measures:**
- `quantity_sold`: Represents the number of units sold per product in an order. This measure helps in analyzing demand trends and inventory planning.
- `unit_price`: The price at which each unit was sold at the time of the transaction. Useful for revenue and margin calculations.
- `discount_amount`: Any discount applied to the sale. This allows evaluation of promotional effectiveness.
- `total_amount`: Final amount for the line item, calculated as `(quantity_sold × unit_price - discount_amount)`. It provides the actual revenue contribution of each sale.

**Foreign Keys:**
- `date_key` → `dim_date`  
- `product_key` → `dim_product`  
- `customer_key` → `dim_customer`  

These foreign keys link the fact table to descriptive dimensions, enabling rich analytical queries.

## Dimension Table: dim_date

**Purpose:** Provides a comprehensive view of dates to support time-based analyses such as sales trends, seasonality, and quarterly performance.  
**Type:** Conformed dimension (can be reused in multiple fact tables)

**Attributes:**
- `date_key` (PK): Surrogate key in `YYYYMMDD` format, uniquely identifies each date.
- `full_date`: The actual calendar date.
- `day_of_week`: Name of the day (Monday, Tuesday, etc.), useful for weekday/weekend analysis.
- `month`: Numeric representation of the month (1-12) for grouping purposes.
- `month_name`: Name of the month (January, February, etc.).
- `quarter`: Indicates the quarter (Q1-Q4) for quarterly reporting.
- `year`: Calendar year of the date.
- `is_weekend`: Boolean flag to easily identify weekends for retail behavior analysis.

## Dimension Table: dim_product

**Purpose:** Stores detailed information about products sold, enabling product-level performance and category-based analysis.  
**Type:** Conformed dimension

**Attributes:**
- `product_key` (PK): Surrogate key to uniquely identify each product.
- `product_id`: Original identifier from the source system.
- `product_name`: Name of the product.
- `category`: Product category, allowing grouping and trend analysis.
- `sub_category`: Further classification within the category.
- `brand`: Brand of the product, useful for brand performance evaluation.
- `price`: Standard unit price.
- `unit`: Measurement unit (e.g., piece, kg), ensuring consistency in reporting.

## Dimension Table: dim_customer

**Purpose:** Captures customer information to support segmentation, loyalty analysis, and geographic reporting.  
**Type:** Conformed dimension

**Attributes:**
- `customer_key` (PK): Surrogate key to uniquely identify each customer.
- `customer_id`: Original customer ID from the source system.
- `first_name`: Customer's first name.
- `last_name`: Customer's last name.
- `email`: Contact email for marketing or notifications.
- `phone`: Contact phone number.
- `city`: Customer's city of residence.
- `state`: State for regional analysis.
- `country`: Country for international reporting.
- `registration_date`: Date when the customer first registered, supporting lifetime value calculations.

## Relationships

- `fact_sales.date_key` → `dim_date.date_key`  
- `fact_sales.product_key` → `dim_product.product_key`  
- `fact_sales.customer_key` → `dim_customer.customer_key`  

These relationships allow joining the fact table with dimension tables to perform multidimensional analysis, such as total sales by product, customer, or time period.

## Summary

This star schema is designed to provide a **high-performance, intuitive structure** for analyzing sales data. The fact table captures all transactional data at the line-item level, while the dimension tables provide descriptive context for time, products, and customers. This schema will enable FlexiMart to generate meaningful analytical reports, including sales trends, top-performing products, and customer behavior insights.

Section 2:Design Decisions

The star schema is designed at the transaction line-item level, where each row in the fact table represents a single product sold within an order. This granularity was chosen because it preserves the most detailed sales information, enabling flexible analysis such as product-level performance, discount impact, and customer purchasing behavior. From this detailed level, higher-level summaries like daily, monthly, or yearly sales can be easily derived.

Surrogate keys are used instead of natural keys to ensure stability and consistency within the data warehouse. Natural keys from source systems may change or differ across systems, whereas surrogate keys remain fixed, improve join performance, and support historical tracking through Slowly Changing Dimensions.

This star schema supports OLAP such as drill-down and roll-up operations by separating numerical measures in the fact table from descriptive attributes in dimension tables. Users can roll up data for summary reporting or drill down to detailed transactions using hierarchical attributes such as date, product category, and customer location.

Section 3:sample Data Flow

Source Transaction
Order#101
Customer: John Doe
Product: Laptop
Quantity: 2
Unit Price: 50,000
Order Date: 2024-01-15

Data Warehouse Representation

fact_sales (sample row):

date_key: 20240115
product_key: 5
customer_key: 12
quantity_sold: 2
unit_price: 50000
total_amount: 100000

dim_date (sample row):

date_key: 20240115
full_date: 2024-01-15
month: 1
quarter: Q1

dim_product (sample row):

product_key: 5
product_name: Laptop
category: Electronics

dim_customer (sample row):

customer_key: 12
customer_name: John Doe
city: Mumbai