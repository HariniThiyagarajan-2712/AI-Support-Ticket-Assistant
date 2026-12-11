
import os
from pymongo import MongoClient
from dotenv import load_dotenv
from urllib.parse import quote_plus

load_dotenv()

username = quote_plus(os.getenv("MONGODB_USERNAME"))
password = quote_plus(os.getenv("MONGODB_PASSWORD"))
host = os.getenv("MONGODB_HOST")
DB_NAME = os.getenv("DB_NAME")

MONGODB_URI = (
    f"mongodb+srv://{username}:{password}@{host}/"
)

client = MongoClient(
    MONGODB_URI,
    serverSelectionTimeoutMS=10000
)

db = client[DB_NAME]
tickets_collection = db["tickets"]

try:
    client.admin.command("ping")
    print("MongoDB connected successfully!")

except Exception as e:
    print("Connection failed:", e)
