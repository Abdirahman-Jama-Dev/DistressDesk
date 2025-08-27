from app.infra.db import engine, Base
# Import models so SQLAlchemy knows about the tables
from app.adapters.repo_sqlalchemy.models import LeadORM  # noqa: F401

def main():
    Base.metadata.create_all(bind=engine)
    print("SQLite schema created (leads table).")

if __name__ == "__main__":
    main()
