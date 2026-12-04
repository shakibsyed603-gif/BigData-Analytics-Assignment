// Project 2: IoT Telemetry Analytics
// MongoDB Bucket Pattern, Indexing and Aggregation

const iotDB = db.getSiblingDB("iot_telemetry_db");
const buckets = iotDB.HourlyBuckets;

// Reset collection for repeatable execution
buckets.deleteMany({});

// Sensor telemetry readings
const readings = [
    { sensorId: "SENSOR_01", timestamp: ISODate("2026-12-04T09:00:00Z"), temperature: 28.5, humidity: 60 },
    { sensorId: "SENSOR_01", timestamp: ISODate("2026-12-04T09:15:00Z"), temperature: 29.0, humidity: 62 },
    { sensorId: "SENSOR_01", timestamp: ISODate("2026-12-04T09:30:00Z"), temperature: 31.5, humidity: 65 },
    { sensorId: "SENSOR_01", timestamp: ISODate("2026-12-04T10:00:00Z"), temperature: 33.0, humidity: 68 },
    { sensorId: "SENSOR_01", timestamp: ISODate("2026-12-04T10:15:00Z"), temperature: 34.5, humidity: 70 },
    { sensorId: "SENSOR_02", timestamp: ISODate("2026-12-04T09:00:00Z"), temperature: 26.0, humidity: 55 },
    { sensorId: "SENSOR_02", timestamp: ISODate("2026-12-04T09:15:00Z"), temperature: 27.5, humidity: 58 },
    { sensorId: "SENSOR_02", timestamp: ISODate("2026-12-04T09:30:00Z"), temperature: 28.0, humidity: 60 },
    { sensorId: "SENSOR_02", timestamp: ISODate("2026-12-04T10:00:00Z"), temperature: 30.0, humidity: 63 },
    { sensorId: "SENSOR_02", timestamp: ISODate("2026-12-04T10:15:00Z"), temperature: 32.0, humidity: 65 }
];

// 1. GROUP READINGS INTO HOURLY BUCKETS
print("\n========== CREATE HOURLY BUCKETS ==========");

const grouped = {};

readings.forEach(reading => {
    const hour = new Date(reading.timestamp);
    hour.setUTCMinutes(0, 0, 0);

    const bucketStart = hour.toISOString();
    const key = reading.sensorId + "_" + bucketStart;

    if (!grouped[key]) {
        grouped[key] = {
            sensorId: reading.sensorId,
            bucketStart: hour,
            bucketEnd: new Date(hour.getTime() + 60 * 60 * 1000),
            readings: []
        };
    }

    grouped[key].readings.push({
        timestamp: reading.timestamp,
        temperature: reading.temperature,
        humidity: reading.humidity
    });
});

const bucketDocuments = Object.values(grouped).map(bucket => ({
    sensorId: bucket.sensorId,
    bucketStart: bucket.bucketStart,
    bucketEnd: bucket.bucketEnd,
    count: bucket.readings.length,
    readings: bucket.readings
}));

if (bucketDocuments.length > 0) {
    buckets.insertMany(bucketDocuments);
}

print("Total hourly buckets created: " + buckets.countDocuments());

// 2. DISPLAY BUCKET DOCUMENTS
print("\n========== STORED HOURLY BUCKETS ==========");

buckets.find().sort({ sensorId: 1, bucketStart: 1 }).forEach(bucket => {
    printjson(bucket);
});

// 3. CREATE COMPOUND INDEX
print("\n========== CREATE COMPOUND INDEX ==========");

printjson(buckets.createIndex({ sensorId: 1, bucketStart: -1 }));

// 4. HOURLY SENSOR ANALYTICS
print("\n========== HOURLY SENSOR ANALYTICS ==========");

buckets.aggregate([
    { $unwind: "$readings" },
    {
        $group: {
            _id: {
                sensorId: "$sensorId",
                hour: "$bucketStart"
            },
            averageTemperature: { $avg: "$readings.temperature" },
            averageHumidity: { $avg: "$readings.humidity" },
            totalReadings: { $sum: 1 },
            maximumTemperature: { $max: "$readings.temperature" }
        }
    },
    {
        $project: {
            _id: 0,
            sensorId: "$_id.sensorId",
            hour: "$_id.hour",
            averageTemperature: { $round: ["$averageTemperature", 2] },
            averageHumidity: { $round: ["$averageHumidity", 2] },
            totalReadings: 1,
            maximumTemperature: 1
        }
    },
    { $sort: { sensorId: 1, hour: 1 } }
]).forEach(result => printjson(result));

// 5. HIGH-TEMPERATURE ALERTS
print("\n========== HIGH TEMPERATURE ALERTS (ABOVE 32 C) ==========");

buckets.aggregate([
    { $unwind: "$readings" },
    { $match: { "readings.temperature": { $gt: 32 } } },
    {
        $project: {
            _id: 0,
            sensorId: 1,
            timestamp: "$readings.timestamp",
            temperature: "$readings.temperature",
            alert: { $literal: "HIGH TEMPERATURE" }
        }
    },
    { $sort: { timestamp: 1 } }
]).forEach(alert => printjson(alert));

print("\nIoT Telemetry project completed successfully.");
