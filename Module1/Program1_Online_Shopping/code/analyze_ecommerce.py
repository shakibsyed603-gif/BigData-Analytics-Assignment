import csv
import json
import re
from pathlib import Path
from collections import defaultdict

# Locate input and output directories
BASE_DIR = Path(__file__).resolve().parents[1]
INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"

# 1. Read structured CSV data
customers_file = INPUT_DIR / "customers.csv"
membership_ages = defaultdict(list)

with open(customers_file, "r", newline="") as file:
    reader = csv.DictReader(file)

    for customer in reader:
        membership = customer["membership"]
        age = int(customer["age"])
        membership_ages[membership].append(age)

# Calculate average age by membership
averages = {
    membership: sum(ages) / len(ages)
    for membership, ages in membership_ages.items()
}

# 2. Read semi-structured JSON data
transactions_file = INPUT_DIR / "transactions.json"

with open(transactions_file, "r") as file:
    transactions = json.load(file)

coupon_results = []

for transaction in transactions:
    coupon = transaction.get("coupon", "No coupon")
    coupon_results.append(
        f"Transaction {transaction['transaction_id']}: {coupon}"
    )

# 3. Analyze unstructured review text
reviews_file = INPUT_DIR / "reviews.txt"

with open(reviews_file, "r") as file:
    reviews = file.read().lower()

positive_words = ["excellent", "fast", "amazing", "great", "happy"]
negative_words = ["bad", "slow", "poor"]

positive_count = sum(
    len(re.findall(r"\b" + word + r"\b", reviews))
    for word in positive_words
)

negative_count = sum(
    len(re.findall(r"\b" + word + r"\b", reviews))
    for word in negative_words
)

# Prepare results
results = []

results.append("BIG DATA ANALYTICS - PROGRAM 1")
results.append("ONLINE SHOPPING WEBSITE DATA ANALYSIS")
results.append("=" * 45)

results.append("\n1. STRUCTURED DATA - CUSTOMER CSV")
results.append(f"Total customers: {sum(map(len, membership_ages.values()))}")

for membership, average in averages.items():
    results.append(
        f"Average age of {membership} members: {average:.2f}"
    )

results.append("\n2. SEMI-STRUCTURED DATA - TRANSACTION JSON")
results.append(f"Total transactions: {len(transactions)}")

for result in coupon_results:
    results.append(result)

results.append("\n3. UNSTRUCTURED DATA - PRODUCT REVIEWS")
results.append(f"Positive word count: {positive_count}")
results.append(f"Negative word count: {negative_count}")

results.append("\nAnalysis completed successfully.")

# Save and display output
output_text = "\n".join(results)

OUTPUT_DIR.mkdir(exist_ok=True)

output_file = OUTPUT_DIR / "program1_output.txt"
output_file.write_text(output_text + "\n")

print(output_text)
print(f"\nOutput saved to: {output_file}")
