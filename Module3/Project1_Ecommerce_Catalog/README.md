# Project 1 – E-commerce Catalog

## 1. Overview

This project demonstrates how MongoDB can manage an e-commerce product catalog using flexible document structures. It stores different product categories with their respective specifications and performs indexing, queries, and aggregation.

## 2. Technologies Used

- MongoDB Community Server 9.0.8
- MongoDB Shell (mongosh) 2.14.3
- JavaScript

## 3. Database Details

- Database: `ecommerce_db`
- Collection: `Products`

## 4. Operations Performed

1. Insert five sample products from different categories.
2. Store product-specific specifications using flexible document structures.
3. Create a compound index on category and price.
4. Create a wildcard index on product specifications.
5. Retrieve Electronics products priced above 20,000.
6. Perform category-wise aggregation to calculate product count, average price, minimum price, and maximum price.

## 5. Project Structure

```text
Project1_Ecommerce_Catalog/
├── input/
│   └── products.json
├── code/
│   └── ecommerce_catalog.js
└── output/
    └── project1_output.txt
```

## 6. Execution

From the repository root, run:

```bash
mongosh --quiet --file Module3/Project1_Ecommerce_Catalog/code/ecommerce_catalog.js
```

To save the output:

```bash
mongosh --quiet --file Module3/Project1_Ecommerce_Catalog/code/ecommerce_catalog.js | tee Module3/Project1_Ecommerce_Catalog/output/project1_output.txt
```

## 7. Expected Result

- Five product documents are inserted.
- Compound and wildcard indexes are created.
- Electronics products above 20,000 are retrieved.
- Category-wise product statistics are generated.

Sample aggregation results:

| Category | Product Count | Average Price |
|---|---:|---:|
| Electronics | 3 | 31,166.67 |
| Furniture | 2 | 10,250.00 |

## 8. Conclusion

This project demonstrates MongoDB's flexible schema design, indexing techniques, product queries, and aggregation capabilities for an e-commerce catalog.
