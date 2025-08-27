from datetime import date
from app.infra.db import SessionLocal
from app.adapters.repo_sqlalchemy.models import LeadORM

def main():
    db = SessionLocal()
    try:
        row = LeadORM(
            source="tax_delinquent",
            county="Franklin",
            address="123 Sample St",
            city="Columbus",
            state="OH",
            zip="43206",
            owner_name="Jane Doe",
            apn="010-123456",
            balance_owed=3821.44,
            case_number=None,
            filing_date=date(2024, 11, 10),
            status="delinquent",
            motivation_score=75.0,
        )
        db.add(row)
        db.commit()

        # read back
        count = db.query(LeadORM).count()
        first = db.query(LeadORM).first()
        print(f"Row count: {count}")
        print(f"First row address: {first.address if first else None}")
    finally:
        db.close()

if __name__ == "__main__":
    main()
