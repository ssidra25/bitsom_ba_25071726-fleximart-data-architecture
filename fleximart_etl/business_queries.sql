/* ============================================================
   business_queries.sql
   Database: fleximart
   ============================================================ */


/* ============================================================
   Query 1: Customer Purchase History
   Business Question:
   "List customers who have placed at least 2 orders and have
    spent more than ₹5000 in total. Show customer name, total
    orders, and total amount spent."

   Expected:
   - Customers with 2+ orders
   - Total spending > 5000
   ============================================================ */

SELECT
    c.customer_id,
    CONCAT(c.first_name, ' ', c.last_name) AS customer_name,
    COUNT(DISTINCT o.order_id) AS total_orders,
    SUM(oi.subtotal) AS total_spent
FROM customers c
JOIN orders o
    ON c.customer_id = o.customer_id
JOIN order_items oi
    ON o.order_id = oi.order_id
GROUP BY
    c.customer_id,
    c.first_name,
    c.last_name
HAVING
    COUNT(DISTINCT o.order_id) >= 2
    AND SUM(oi.subtotal) > 5000;



/* ============================================================
   Query 2: Product Sales Analysis
   Business Question:
   "For each product category, show the category name, number
    of different products sold, total quantity sold, and total
    revenue generated. Only include categories that have
    generated more than ₹10,000 in revenue."

   Expected:
   - GROUP BY category
   - HAVING revenue > 10000
   ============================================================ */

SELECT
    p.category,
    COUNT(DISTINCT p.product_id) AS num_products,
    SUM(oi.quantity) AS total_quantity_sold,
    SUM(oi.subtotal) AS total_revenue
FROM products p
JOIN order_items oi
    ON p.product_id = oi.product_id
GROUP BY
    p.category
HAVING
    SUM(oi.subtotal) > 10000
ORDER BY
    total_revenue DESC;



/* ============================================================
   Query 3: Monthly Sales Trend
   Business Question:
   "Show monthly sales trends for the year 2024. For each month,
    display the month name, total number of orders, total revenue,
    and the running total of revenue."

   Expected:
   - Month-wise aggregation
   - Cumulative revenue using window function
   ============================================================ */

SELECT
    MONTHNAME(month_start) AS month_name,
    total_orders,
    monthly_revenue,
    SUM(monthly_revenue) OVER (ORDER BY month_start) AS cumulative_revenue
FROM (
    SELECT
        DATE_FORMAT(o.order_date, '%Y-%m-01') AS month_start,
        COUNT(DISTINCT o.order_id) AS total_orders,
        SUM(oi.subtotal) AS monthly_revenue
    FROM orders o
    JOIN order_items oi
        ON o.order_id = oi.order_id
    WHERE YEAR(o.order_date) = 2024
    GROUP BY DATE_FORMAT(o.order_date, '%Y-%m-01')
) t
ORDER BY month_start;