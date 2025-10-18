import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from connection.connect import engine, Base
from model.models import *

def make_migration():
    print("🛠️  Creating tables...")
    Base.metadata.create_all(bind=engine)
    print("✅ Migration completed successfully!")

if __name__ == "__main__":
    make_migration()
