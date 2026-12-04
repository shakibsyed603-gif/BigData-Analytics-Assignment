// Program 1: Library Management System
// MongoDB CRUD Operations

const dbLibrary = db.getSiblingDB("library_db");

// Use a dedicated collection and reset it for repeatable execution
dbLibrary.Books.deleteMany({});

// 1. CREATE - Insert books
print("\n========== INSERT BOOKS ==========");

dbLibrary.Books.insertMany([
    {
        _id: 1,
        title: "Introduction to MongoDB",
        author: "Andrew Morgan",
        category: "Database",
        price: 450,
        available: true
    },
    {
        _id: 2,
        title: "Python Programming",
        author: "John Smith",
        category: "Programming",
        price: 550,
        available: true
    },
    {
        _id: 3,
        title: "Data Structures and Algorithms",
        author: "Robert Lafore",
        category: "Computer Science",
        price: 650,
        available: true
    },
    {
        _id: 4,
        title: "Big Data Analytics",
        author: "Anil Maheshwari",
        category: "Big Data",
        price: 700,
        available: false
    },
    {
        _id: 5,
        title: "Machine Learning Basics",
        author: "Tom Mitchell",
        category: "Artificial Intelligence",
        price: 600,
        available: true
    }
]);

print("Inserted " + dbLibrary.Books.countDocuments() + " books.");

// 2. READ - Display all books
print("\n========== ALL BOOKS ==========");

dbLibrary.Books.find().sort({ _id: 1 }).forEach(book => printjson(book));

// 3. READ - Find available books
print("\n========== AVAILABLE BOOKS ==========");

dbLibrary.Books.find({ available: true }).forEach(book => {
    print(book.title + " - " + book.author);
});

// 4. UPDATE - Change the price of a book
print("\n========== UPDATE BOOK ==========");

const updateResult = dbLibrary.Books.updateOne(
    { _id: 2 },
    { $set: { price: 500 } }
);

print("Books updated: " + updateResult.modifiedCount);

// 5. DELETE - Remove a book
print("\n========== DELETE BOOK ==========");

const deleteResult = dbLibrary.Books.deleteOne({ _id: 4 });

print("Books deleted: " + deleteResult.deletedCount);

// 6. FINAL COLLECTION
print("\n========== FINAL BOOK COLLECTION ==========");

dbLibrary.Books.find().sort({ _id: 1 }).forEach(book => printjson(book));

print("\nTotal books remaining: " + dbLibrary.Books.countDocuments());
print("\nLibrary Management CRUD operations completed successfully.");
