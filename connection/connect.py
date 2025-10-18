from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Dùng URL thay vì psycopg2.connect()
DATABASE_URL = "postgresql+psycopg2://postgres:nghiabui1234@localhost/fastapi"

# Tạo engine
engine = create_engine(DATABASE_URL, echo=True)

# Tạo session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base dùng cho model kế thừa
Base = declarative_base()

print("✅ Database connection established successfully.")
