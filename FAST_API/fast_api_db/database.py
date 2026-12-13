from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "mysql+pymysql://root:Sanket%402811@localhost:3306/studentdb"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
Base = declarative_base()

try:
    connection = engine.connect()
    print("Database Connected Successfully!")
    connection.close()

except Exception as e:
    print("Database Connection Failed:", e)
