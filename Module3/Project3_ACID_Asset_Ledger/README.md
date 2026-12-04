# Project 3 – ACID Asset Ledger

## Overview

The ACID Asset Ledger demonstrates secure asset transfers between accounts using MongoDB multi-document transactions and Python PyMongo.

The project uses a MongoDB single-node replica set to support ACID transaction operations. It maintains account balances and records successful transactions in an audit log.

## Technologies Used

- Python 3
- MongoDB 9.0.8
- PyMongo 4.20.2
- MongoDB Replica Set (`rs0`)

## Project Structure

```text
Project3_ACID_Asset_Ledger/
├── input/
├── code/
│   └── asset_ledger.py
└── output/
    └── project3_output.txt
```

## Features

1. Account initialization with sample account details.
2. Atomic transfer of assets between two accounts.
3. Debit and credit operations within a MongoDB transaction.
4. Insufficient-balance validation.
5. Transaction rollback when a transfer fails.
6. Audit logging of successful transactions.
7. Display of account balances and transaction records.

## Database Design

**Database:** `asset_ledger_db`

**Collections:**

- `accounts`: Stores account IDs, account-holder names and balances.
- `audit_logs`: Stores successful transaction details, amounts, status and timestamps.

## Sample Transaction

Initial balances:

| Account | Balance |
|---|---:|
| Alice (ACC001) | 10,000 |
| Bob (ACC002) | 5,000 |

Successful transfer: 2,000 from Alice to Bob.

Final balances:

| Account | Balance |
|---|---:|
| Alice (ACC001) | 8,000 |
| Bob (ACC002) | 7,000 |

## Rollback Testing

A second transfer of 20,000 was attempted from Alice, whose available balance was 8,000.

The transaction failed due to insufficient balance. No account changes or audit record were committed for this failed transfer.

## ACID Properties

- **Atomicity:** Debit, credit and audit insertion are performed within one transaction.
- **Consistency:** Account balances remain consistent after successful transfers.
- **Isolation:** MongoDB transaction isolation protects concurrent operations.
- **Durability:** Successfully committed changes persist in MongoDB.

## Execution

```bash
source .venv/bin/activate
python3 code/asset_ledger.py
```

## Output

Execution results are stored in:

`output/project3_output.txt`

The project successfully demonstrates asset transfers, transaction rollback and audit logging using MongoDB ACID transactions.
