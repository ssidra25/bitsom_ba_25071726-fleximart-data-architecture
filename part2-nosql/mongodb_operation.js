
// File: mongodb_operations.js // Description: Performs 5 MongoDB operations on the products collection

const { MongoClient } = require('mongodb'); const fs = require('fs');

const uri = 'mongodb://localhost:27017'; const client = new MongoClient(uri);

async function runOperations() { try { await client.connect(); const db = client.db('myshop'); const products = db.collection('products');

// Operation 1: Load Data
// Import JSON data from products_catalog.json into 'products' collection
const data = JSON.parse(fs.readFileSync('products_catalog.json', 'utf8'));
await products.insertMany(data);
console.log('Operation 1: Data loaded');

// Operation 2: Basic Query
// Find all Electronics with price < 50000, return only name, price, stock
const electronics = await products.find(
  { category: 'Electronics', price: { $lt: 50000 } },
  { projection: { name: 1, price: 1, stock: 1, _id: 0 } }
).toArray();
console.log('Operation 2: Electronics < 50000:', electronics);

// Operation 3: Review Analysis
// Find products with average rating >= 4
const avgRatedProducts = await products.aggregate([
  { $unwind: '$reviews' },
  { $group: { _id: '$_id', name: { $first: '$name' }, avgRating: { $avg: '$reviews.rating' } } },
  { $match: { avgRating: { $gte: 4 } } }
]).toArray();
console.log('Operation 3: Avg rating >=4:', avgRatedProducts);

// Operation 4: Update Operation
// Add a new review to product ELEC001
await products.updateOne(
  { product_id: 'ELEC001' },
  { $push: { reviews: { user: 'U999', rating: 4, comment: 'Good value', date: new Date() } } }
);
console.log('Operation 4: Review added to ELEC001');

// Operation 5: Complex Aggregation
// Calculate average price by category and count products, sort by avg_price descending
const categoryStats = await products.aggregate([
  { $group: { _id: '$category', avg_price: { $avg: '$price' }, product_count: { $sum: 1 } } },
  { $sort: { avg_price: -1 } }
]).toArray();
console.log('Operation 5: Avg price by category:', categoryStats);

} finally { await client.close(); } }

runOperations().catch(console.dir);