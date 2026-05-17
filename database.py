import pymongo
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# 1. MySQL Configuration
# Replace user, password, and database name with your actual credentials
MYSQL_URL = "mysql+pymysql://root:@localhost/mydb"
try:
    mysql_engine = create_engine(MYSQL_URL)
    MySQLSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=mysql_engine)
except Exception as e:
    print(f"Warning: Could not connect to MySQL: {e}")
    mysql_engine = None
    MySQLSessionLocal = None

# 2. PostgreSQL Configuration
# Replace user, password, and database name with your actual credentials
POSTGRES_URL = "postgresql://postgres:password@localhost/mydb"
try:
    postgres_engine = create_engine(POSTGRES_URL)
    PostgresSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=postgres_engine)
except Exception as e:
    print(f"Warning: Could not connect to PostgreSQL: {e}")
    postgres_engine = None
    PostgresSessionLocal = None

# Base for SQLAlchemy Models
Base = declarative_base()

# 3. MongoDB Configuration
# Replace with your actual connection string
MONGO_URL = "mongodb://localhost:27017/mydb"
try:
    mongo_client = pymongo.MongoClient(MONGO_URL, serverSelectionTimeoutMS=2000)
    mongo_db = mongo_client["mydb"]
    mongo_collection = mongo_db["items"]
except Exception as e:
    print(f"Warning: Could not connect to MongoDB: {e}")
    mongo_client = None
    mongo_collection = None

# Dependency injection for SQL DB sessions
def get_mysql_db():
    if not MySQLSessionLocal:
        raise Exception("MySQL connection is not configured properly.")
    db = MySQLSessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_postgres_db():
    if not PostgresSessionLocal:
        raise Exception("PostgreSQL connection is not configured properly.")
    db = PostgresSessionLocal()
    try:
        yield db
    finally:
        db.close()
