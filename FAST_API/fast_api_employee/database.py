
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "mysql+pymysql://root:Sanket@2811@localhost:3306/employeedb"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

try:
    connection = engine.connect()
    print("Database Connected Successfully!")
    connection.close()

except Exception as e:
    print("Database Connection Failed:", e)
