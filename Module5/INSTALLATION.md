
# Module 5 – Installation and Execution Guide

## 1. Prerequisites

The following software is required:

- Ubuntu 26.04 LTS or compatible Linux environment
- OpenJDK 17
- Python 3.14
- Python virtual environment support
- pip package manager

## 2. Verify Java and Python

Check Java:

```bash
java -version
```

Check Python:

```bash
python3 --version
```

Check pip:

```bash
python3 -m pip --version
```

## 3. Install Required Ubuntu Packages

Update the package list:

```bash
sudo apt update
```

Install Python virtual environment and pip support:

```bash
sudo apt install python3-venv python3-pip
```

## 4. Create and Activate Virtual Environment

Navigate to the project directory:

```bash
cd ~/BigData_Assignment
```

Create the virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

## 5. Install PySpark and Dependencies

Upgrade pip:

```bash
python3 -m pip install --upgrade pip
```

Install PySpark:

```bash
python3 -m pip install pyspark==4.1.3
```

Install NumPy for Spark MLlib:

```bash
python3 -m pip install numpy
```

## 6. Verify Spark Installation

Check the PySpark version:

```bash
python3 -c "import pyspark; print(pyspark.__version__)"
```

Check NumPy:

```bash
python3 -c "import numpy; print(numpy.__version__)"
```

Check Spark:

```bash
spark-submit --version
```

## 7. Run the Programs

Ensure the virtual environment is activated and the terminal is in the project root directory.

### Program 1 – Movie Review Analysis

```bash
python3 Module5/Program1_Spark_Movie_Reviews/code/movie_review_analysis.py
```

### Program 2 – Website Page Popularity

```bash
python3 Module5/Program2_Page_Popularity/code/page_popularity.py
```

### Case Study 1 – Fraud Detection Stream

```bash
python3 Module5/CaseStudy1_Fraud_Detection_Stream/code/fraud_detection_stream.py
```

### Case Study 2 – PageRank and TF-IDF Search Engine

```bash
python3 Module5/CaseStudy2_Search_PageRank_Indexer/code/pagerank_tfidf_indexer.py
```

## 8. Output Locations

Execution results are stored in the following directories:

- `Module5/Program1_Spark_Movie_Reviews/output/`
- `Module5/Program2_Page_Popularity/output/`
- `Module5/CaseStudy1_Fraud_Detection_Stream/output/`
- `Module5/CaseStudy2_Search_PageRank_Indexer/output/`

## 9. Important Notes

- The programs use Spark local mode (`local[*]`) and do not require a Spark cluster.
- Local file processing is configured using `spark.hadoop.fs.defaultFS=file:///`.
- OpenJDK 17 is used for the tested Spark environment.
- NumPy is required for Spark MLlib components used in the PageRank and TF-IDF case study.
- The fraud detection suspension action is simulated and does not block actual bank cards.
- Spark may display native Hadoop library or hostname warnings in WSL. These warnings did not prevent successful execution in the tested environment.
