// Project 1: Ecommerce Catalog
// Polymorphic Schema, Indexing and Aggregation

const ecommerceDB = db.getSiblingDB("ecommerce_db");
const products = ecommerceDB.Products;

// Reset collection for repeatable execution
products.deleteMany({});

// 1. INSERT PRODUCTS
print("\n========== INSERT PRODUCTS ==========");

products.insertMany([
    {
        _id: 1,
        name: "Laptop",
        category: "Electronics",
        price: 65000,
        brand: "Dell",
        specifications: {
            processor: "Intel i5",
            ram: "16GB",
            storage: "512GB SSD"
        }
    },
    {
        _id: 2,
        name: "Smartphone",
        category: "Electronics",
        price: 25000,
        brand: "Samsung",
        specifications: {
            display: "AMOLED",
            battery: "5000mAh",
            camera: "50MP"
        }
    },
    {
        _id: 3,
        name: "Office Chair",
        category: "Furniture",
        price: 8500,
        brand: "Green Soul",
        material: "Mesh",
        features: ["Adjustable", "Ergonomic"]
    },
    {
        _id: 4,
        name: "Study Table",
        category: "Furniture",
        price: 12000,
        brand: "WoodCraft",
        material: "Engineered Wood",
        dimensions: "120x60 cm"
    },
    {
        _id: 5,
        name: "Headphones",
        category: "Electronics",
        price: 3500,
        brand: "Sony",
        specifications: {
            type: "Wireless",
            battery: "30 hours",
            noiseCancellation: true
        }
    }
]);

print("Total products inserted: " + products.countDocuments());

// 2. DISPLAY PRODUCTS
print("\n========== ALL PRODUCTS ==========");

products.find().sort({ _id: 1 }).forEach(product => printjson(product));

// 3. POLYMORPHIC SCHEMA DEMONSTRATION
print("\n========== POLYMORPHIC SCHEMA ==========");

products.find({}, { _id: 0, name: 1, category: 1, specifications: 1, material: 1, features: 1 })
    .sort({ _id: 1 })
    .forEach(product => printjson(product));

// 4. CREATE COMPOUND INDEX
print("\n========== COMPOUND INDEX ==========");

printjson(products.createIndex({ category: 1, price: -1 }));

// 5. CREATE WILDCARD INDEX FOR DYNAMIC SPECIFICATION FIELDS
print("\n========== WILDCARD INDEX ==========");

printjson(products.createIndex({ "specifications.$**": 1 }));

// 6. DISPLAY INDEX INFORMATION
print("\n========== INDEX INFORMATION ==========");

products.getIndexes().forEach(index => printjson(index));

// 7. QUERY PRODUCTS BY CATEGORY AND PRICE
print("\n========== ELECTRONICS ABOVE 20000 ==========");

products.find({
    category: "Electronics",
    price: { $gt: 20000 }
}).sort({ price: -1 }).forEach(product => printjson(product));

// 8. AGGREGATION: CATEGORY-WISE PRODUCT ANALYSIS
print("\n========== CATEGORY-WISE AGGREGATION ==========");

products.aggregate([
    {
        $group: {
            _id: "$category",
            totalProducts: { $sum: 1 },
            averagePrice: { $avg: "$price" },
            minimumPrice: { $min: "$price" },
            maximumPrice: { $max: "$price" }
        }
    },
    {
        $project: {
            _id: 0,
            category: "$_id",
            totalProducts: 1,
            averagePrice: { $round: ["$averagePrice", 2] },
            minimumPrice: 1,
            maximumPrice: 1
        }
    },
    {
        $sort: { category: 1 }
    }
]).forEach(result => printjson(result));

print("\nEcommerce Catalog project completed successfully.");
