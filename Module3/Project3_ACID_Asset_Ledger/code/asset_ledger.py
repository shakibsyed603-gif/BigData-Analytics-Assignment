
from pymongo import MongoClient
from pymongo.errors import PyMongoError
from bson.decimal128 import Decimal128
from datetime import datetime, timezone

# MongoDB replica set connection
client = MongoClient(
    "mongodb://127.0.0.1:27017/?replicaSet=rs0"
)

db = client["asset_ledger_db"]
accounts = db["accounts"]
audit_logs = db["audit_logs"]


def initialize_accounts():
    """Initialize sample asset-holder accounts."""

    accounts.delete_many({})
    audit_logs.delete_many({})

    accounts.insert_many([
        {
            "account_id": "ACC001",
            "holder": "Alice",
            "balance": Decimal128("10000.00")
        },
        {
            "account_id": "ACC002",
            "holder": "Bob",
            "balance": Decimal128("5000.00")
        }
    ])

    print("Sample accounts initialized successfully.")


def transfer_assets(sender_id, receiver_id, amount):
    """Transfer assets using an atomic MongoDB transaction."""

    amount = Decimal128(str(amount))

    try:
        with client.start_session() as session:
            with session.start_transaction():

                sender = accounts.find_one(
                    {"account_id": sender_id},
                    session=session
                )

                receiver = accounts.find_one(
                    {"account_id": receiver_id},
                    session=session
                )

                if sender is None or receiver is None:
                    raise ValueError("Account not found.")

                if amount.to_decimal() <= 0:
                    raise ValueError("Amount must be positive.")

                if sender["balance"].to_decimal() < amount.to_decimal():
                    raise ValueError("Insufficient balance.")

                # Debit sender
                accounts.update_one(
                    {"account_id": sender_id},
                    {"$inc": {"balance": Decimal128(str(-amount.to_decimal()))}},
                    session=session
                )

                # Credit receiver
                accounts.update_one(
                    {"account_id": receiver_id},
                    {"$inc": {"balance": amount}},
                    session=session
                )

                # Record successful transaction
                audit_logs.insert_one({
                    "sender": sender_id,
                    "receiver": receiver_id,
                    "amount": amount,
                    "status": "SUCCESS",
                    "timestamp": datetime.now(timezone.utc)
                }, session=session)

        print(
            f"Transfer of {amount.to_decimal()} "
            f"completed successfully."
        )

    except (PyMongoError, ValueError) as error:
        print("Transaction failed:", error)
        print("Transaction rolled back. No changes committed.")


def display_accounts():
    """Display current account balances."""

    print("\nACCOUNT BALANCES")
    print("-" * 45)

    for account in accounts.find().sort("account_id", 1):
        print(
            account["account_id"],
            "|",
            account["holder"],
            "| Balance:",
            account["balance"].to_decimal()
        )


def display_audit_logs():
    """Display transaction audit records."""

    print("\nTRANSACTION AUDIT LOG")
    print("-" * 45)

    for log in audit_logs.find().sort("_id", 1):
        print(
            log["sender"],
            "->",
            log["receiver"],
            "| Amount:",
            log["amount"].to_decimal(),
            "| Status:",
            log["status"]
        )


def main():

    print("=" * 55)
    print("ACID ASSET LEDGER")
    print("=" * 55)

    # Initialize sample data
    initialize_accounts()

    print("\nINITIAL BALANCES")
    display_accounts()

    # Test 1: Successful transaction
    print("\nTEST 1: SUCCESSFUL ASSET TRANSFER")
    transfer_assets("ACC001", "ACC002", "2000.00")

    print("\nBALANCES AFTER SUCCESSFUL TRANSFER")
    display_accounts()

    # Test 2: Failed transaction
    print("\nTEST 2: TRANSACTION ROLLBACK")
    print("Attempting to transfer 20000.00 from Alice.")

    transfer_assets("ACC001", "ACC002", "20000.00")

    print("\nBALANCES AFTER FAILED TRANSACTION")
    display_accounts()

    # Display audit records
    display_audit_logs()

    print("\nACID ASSET LEDGER EXECUTION COMPLETED.")

    client.close()


if __name__ == "__main__":
    main()

