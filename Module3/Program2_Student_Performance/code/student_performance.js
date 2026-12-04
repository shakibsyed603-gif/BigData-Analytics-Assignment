// Program 2: Student Performance Analysis
// MongoDB Queries and Aggregation

const studentDB = db.getSiblingDB("student_performance_db");

// Reset collection for repeatable execution
studentDB.Students.deleteMany({});

// 1. INSERT STUDENT RECORDS
print("\n========== INSERT STUDENTS ==========");

studentDB.Students.insertMany([
    { _id: 1, name: "Arjun", department: "CSE", marks: 92 },
    { _id: 2, name: "Priya", department: "ISE", marks: 85 },
    { _id: 3, name: "Rahul", department: "CSE", marks: 76 },
    { _id: 4, name: "Sneha", department: "ECE", marks: 95 },
    { _id: 5, name: "Kiran", department: "ISE", marks: 68 },
    { _id: 6, name: "Divya", department: "CSE", marks: 88 }
]);

print("Total students inserted: " + studentDB.Students.countDocuments());

// 2. DISPLAY ALL STUDENTS
print("\n========== ALL STUDENTS ==========");

studentDB.Students.find().sort({ _id: 1 }).forEach(student => {
    printjson(student);
});

// 3. FIND STUDENTS SCORING ABOVE 80
print("\n========== STUDENTS SCORING ABOVE 80 ==========");

studentDB.Students.find(
    { marks: { $gt: 80 } },
    { _id: 0, name: 1, department: 1, marks: 1 }
).sort({ marks: -1 }).forEach(student => {
    printjson(student);
});

// 4. SORT ALL STUDENTS BY MARKS IN DESCENDING ORDER
print("\n========== STUDENT RANKING ==========");

studentDB.Students.find(
    {},
    { _id: 0, name: 1, department: 1, marks: 1 }
).sort({ marks: -1 }).forEach(student => {
    printjson(student);
});

// 5. CALCULATE AVERAGE MARKS USING AGGREGATION
print("\n========== AVERAGE MARKS ==========");

studentDB.Students.aggregate([
    {
        $group: {
            _id: null,
            averageMarks: { $avg: "$marks" },
            highestMarks: { $max: "$marks" },
            lowestMarks: { $min: "$marks" },
            totalStudents: { $sum: 1 }
        }
    },
    {
        $project: {
            _id: 0,
            averageMarks: { $round: ["$averageMarks", 2] },
            highestMarks: 1,
            lowestMarks: 1,
            totalStudents: 1
        }
    }
]).forEach(result => printjson(result));

// 6. DEPARTMENT-WISE AVERAGE MARKS
print("\n========== DEPARTMENT-WISE PERFORMANCE ==========");

studentDB.Students.aggregate([
    {
        $group: {
            _id: "$department",
            averageMarks: { $avg: "$marks" },
            studentCount: { $sum: 1 }
        }
    },
    {
        $project: {
            _id: 0,
            department: "$_id",
            averageMarks: { $round: ["$averageMarks", 2] },
            studentCount: 1
        }
    },
    {
        $sort: { averageMarks: -1 }
    }
]).forEach(result => printjson(result));

print("\nStudent Performance Analysis completed successfully.");
