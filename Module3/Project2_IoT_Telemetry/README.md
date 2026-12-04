# Project 2 – IoT Telemetry Data Management

## 1. Overview

This project demonstrates how MongoDB can store and analyze IoT sensor readings using time-based hourly buckets. It processes temperature and humidity readings from multiple sensors and identifies high-temperature alerts.

## 2. Technologies Used

- MongoDB Community Server 9.0.8
- MongoDB Shell (mongosh) 2.14.3
- JavaScript

## 3. Database Details

- Database: `iot_telemetry_db`
- Collection: `HourlyBuckets`

## 4. Operations Performed

1. Create sample temperature and humidity readings from two IoT sensors.
2. Group sensor readings into hourly bucket documents.
3. Create a compound index on sensor ID and bucket start time.
4. Calculate average temperature and humidity for each hourly bucket.
5. Calculate reading count and maximum temperature.
6. Identify high-temperature readings using a threshold greater than 32°C.

**Note:** The JSON file in the input folder is provided as a reference dataset. The JavaScript program currently creates its sample readings directly.

## 5. Project Structure

```text
Project2_IoT_Telemetry/
├── input/
│   └── telemetry.json
├── code/
│   └── iot_telemetry.js
└── output/
    └── project2_output.txt
```

## 6. Execution

From the repository root, run:

```bash
mongosh --quiet --file Module3/Project2_IoT_Telemetry/code/iot_telemetry.js
```

To save the output:

```bash
mongosh --quiet --file Module3/Project2_IoT_Telemetry/code/iot_telemetry.js | tee Module3/Project2_IoT_Telemetry/output/project2_output.txt
```

## 7. Expected Result

- Ten sensor readings are grouped into four hourly buckets.
- Average temperature and humidity are calculated for each bucket.
- Reading count and maximum temperature are displayed.
- High-temperature readings above 32°C are identified.

Sample alerts:

| Sensor ID | Temperature |
|---|---:|
| SENSOR_01 | 33°C |
| SENSOR_01 | 34.5°C |

## 8. Conclusion

This project demonstrates MongoDB time-based data grouping, compound indexing, aggregation pipelines, and threshold-based analysis for IoT telemetry data.
