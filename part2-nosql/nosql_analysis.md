NoSQL Justification Report

Section A: Limitations of RDBMS 

1.Relational databases like MySQL work best when data follows a fixed and well-defined schema. In a product catalog, different products often have different attributes. For example, laptops require fields such as RAM, processor, and storage, while shoes need size, color, and material. In an RDBMS, handling this variety usually leads to many nullable columns or multiple tables, making the design complex and inefficient.

2.Frequent schema changes are another challenge. Every time a new product type is added, the database schema must be altered using ALTER TABLE, which can be risky and time-consuming on large datasets. This reduces agility in fast-changing business environments.

3.Storing customer reviews is also difficult in a relational model. Reviews naturally fit a nested structure (reviews belonging to a product), but RDBMS requires separate tables and joins. As the number of reviews grows, queries become more complex and slower due to multiple joins.

Section B: NoSQL Benefits 

1.Flexible schema
MongoDB, a NoSQL document-based database, addresses these problems effectively. It uses a flexible schema, meaning each product can have its own structure. A laptop document can store RAM and processor details, while a shoe document can store size and color, all within the same collection. No schema changes are required when introducing new product types.

2.Embedded documents
MongoDB also supports embedded documents. Customer reviews can be stored directly inside the product document as an array of review objects. This makes data more intuitive, reduces the need for joins, and improves read performance when fetching products along with their reviews.

Horizontal scaliblity
Additionally, MongoDB is designed for horizontal scalability. It supports sharding, which allows data to be distributed across multiple servers. This makes it suitable for large product catalogs with high read and write traffic, ensuring better performance and availability as the system grows.

Section C: Trade-offs

Despite its advantages, MongoDB has some disadvantages compared to MySQL. 
1.First, it provides weaker support for complex transactions. While MongoDB does support transactions, relational databases like MySQL are still stronger and more mature in handling multi-table, ACID-compliant transactions.

2.Second, data consistency can be harder to enforce in MongoDB due to its flexible schema. Without strict constraints like foreign keys, developers must handle validation at the application level. This increases the risk of inconsistent or duplicate data if not carefully managed.