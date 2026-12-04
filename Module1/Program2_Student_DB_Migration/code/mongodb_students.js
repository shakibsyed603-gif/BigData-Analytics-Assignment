db = db.getSiblingDB("college_db");

// Clear previous records for a fresh execution
db.students.deleteMany({});

// Insert the same six students
const result = db.students.insertMany([
    {
        student_id: 101,
        name: "Aarav Sharma",
        department: "CSE",
        semester: 5,
        cgpa: 8.75,
        email: "aarav@college.edu"
    },
    {
        student_id: 102,
        name: "Priya Nair",
        department: "ISE",
        semester: 5,
        cgpa: 9.10,
        email: "priya@college.edu"
    },
    {
        student_id: 103,
        name: "Rohan Verma",
        department: "ECE",
        semester: 3,
        cgpa: 7.85,
        email: "rohan@college.edu"
    },
    {
        student_id: 104,
        name: "Sneha Reddy",
        department: "CSE",
        semester: 7,
        cgpa: 8.95,
        email: "sneha@college.edu"
    },
    {
        student_id: 105,
        name: "Karthik Rao",
        department: "AIML",
        semester: 5,
        cgpa: 8.40,
        email: "karthik@college.edu"
    },
    {
        student_id: 106,
        name: "Meera Iyer",
        department: "CSE",
        semester: 3,
        cgpa: 9.25,
        email: "meera@college.edu"
    }
]);

print("=== INSERTION RESULT ===");
print("Students inserted: " + result.insertedIds.length);

print("\n=== ALL STUDENTS ===");
db.students.find({}, {_id: 0}).sort({student_id: 1}).forEach(printjson);

print("\n=== CSE STUDENTS WITH CGPA ABOVE 8.5 ===");
db.students.find(
    {department: "CSE", cgpa: {$gt: 8.5}},
    {_id: 0, name: 1, cgpa: 1}
).forEach(printjson);

// Demonstrate MongoDB's flexible document structure
print("\n=== ADDING A NEW SKILLS FIELD ===");

db.students.updateOne(
    {student_id: 106},
    {$set: {skills: ["Python", "Machine Learning", "MongoDB"]}}
);

print("Added skills field to Meera Iyer:");

printjson(
    db.students.findOne(
        {student_id: 106},
        {_id: 0}
    )
);

print("\nTotal students: " + db.students.countDocuments());

print("\nMongoDB execution completed successfully.");
