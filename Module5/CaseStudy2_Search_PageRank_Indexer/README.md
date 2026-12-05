
# Case Study 2 – Search Engine using PageRank and TF-IDF

## 1. Objective

To develop a search engine ranking system using Apache Spark and PySpark. The system analyzes document links using the PageRank algorithm and measures document relevance using TF-IDF. Both scores are combined to produce a final ranked search index.

## 2. Technologies Used

- Apache Spark 4.1.3
- PySpark
- Python 3.14
- Spark MLlib
- Tokenizer, HashingTF and IDF
- CSV dataset

## 3. Input Dataset

File: `input/wiki_docs.csv`

The dataset contains 7 sample documents with the following fields:

- `doc_id` – Unique document identifier
- `title` – Document title
- `body` – Document content
- `outlinks` – Links to other documents, separated by `|`

The dataset contains 13 directed links. Document D5 is a dangling node because it has no outgoing links.

## 4. Implementation

### 4.1 Document Graph Construction

The program reads the document dataset and extracts outgoing links to construct a directed document graph.

Each document represents a vertex, and each outgoing link represents a directed edge.

### 4.2 PageRank Algorithm

PageRank calculates document importance based on incoming links.

The implementation uses:

- Damping factor: 0.85
- Number of iterations: 15
- Initial rank: Equal rank for every document
- Dangling-node rank redistribution: Enabled

Documents without outgoing links distribute their rank equally among all documents during each iteration.

### 4.3 TF-IDF Processing

The program uses Spark MLlib to calculate document relevance.

The following components are used:

- Tokenizer – Splits document content into words.
- HashingTF – Converts words into numerical feature vectors.
- IDF – Reduces the importance of common terms and gives more weight to informative terms.

The query is:

`spark big data analytics`

Cosine similarity is used to calculate the relevance between the query vector and each document vector.

### 4.4 Hybrid Search Ranking

PageRank and TF-IDF scores are combined using the following formula:

`Final Score = 0.6 × Normalized PageRank + 0.4 × TF-IDF`

The documents are sorted in descending order of their final scores.

## 5. Execution Command

Run from the project root directory:

```bash
python3 Module5/CaseStudy2_Search_PageRank_Indexer/code/pagerank_tfidf_indexer.py
```

## 6. Results

Total documents processed: **7**

Total directed edges: **13**

### Final Search Ranking

| Rank | Document ID | Document Title | Final Score |
|---|---|---|---:|
| 1 | D1 | Apache Spark | 0.751394 |
| 2 | D2 | Big Data Analytics | 0.694518 |
| 3 | D3 | Machine Learning | 0.487806 |
| 4 | D4 | Hadoop Ecosystem | 0.477708 |
| 5 | D5 | Python Programming | 0.084228 |
| 6 | D6 | Data Science | 0.060880 |
| 7 | D7 | Cloud Computing | 0.058278 |

Apache Spark received the highest final score for the selected search query.

## 7. Output File

Execution results are saved in:

`output/case_study2_output.txt`

## 8. Conclusion

The case study successfully demonstrates directed document graph construction, iterative PageRank calculation, dangling-node rank redistribution, TF-IDF processing, and hybrid search ranking using Apache Spark and PySpark.
