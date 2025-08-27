from app.infra.db import engine, Base
from app.adapters.repo_sqlalchemy.models import LeadORM

def main():
    Base.metadata.create_all(bind=engine)
    print("SQLite schema created (leads table).")

if __name__ == "__main__":
    main()
