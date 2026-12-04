# Program 2: Hashtag Analysis using MapReduce

## Objective
To count hashtags from social media text using Hadoop MapReduce.

## Technologies
- Hadoop 3.4.2
- Java 17
- HDFS
- YARN

## Input Dataset
input/tweets.txt

## Java Classes
1. HashtagMapper.java - Extracts hashtags using #\w+.
2. HashtagCombiner.java - Performs local aggregation.
3. HashtagReducer.java - Calculates final hashtag counts.
4. HashtagDriver.java - Configures and executes the job.

## Processing Steps
1. Read tweets from HDFS.
2. Extract hashtags using the Mapper.
3. Convert hashtags to lowercase.
4. Aggregate local counts using the Combiner.
5. Calculate final counts using the Reducer.
6. Store results in HDFS.

## Execution
1. Run chmod +x code/run_hashtag_analysis.sh
2. Execute ./code/run_hashtag_analysis.sh

## Expected Results
| Hashtag | Count |
|---|---:|
| #ai | 2 |
| #bigdata | 4 |
| #hadoop | 2 |
| #machinelearning | 1 |

## Output Files
- output/hashtag-analysis.jar
- output/hashtag_counts.txt
- output/mapreduce_job_output.txt

## Conclusion
The practical demonstrates hashtag extraction and counting using Hadoop MapReduce with Mapper, Combiner and Reducer.
