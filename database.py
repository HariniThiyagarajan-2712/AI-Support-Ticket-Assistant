
import os
import streamlit as st

from pymongo import MongoClient
from dotenv import load_dotenv
from urllib.parse import quote_plus
from pathlib import Path

load_dotenv(Path(__file__).with_name(".env"))

username_raw = os.getenv("MONGODB_USERNAME") or st.secrets["MONGODB_USERNAME"]
password_raw = os.getenv("MONGODB_PASSWORD") or st.secrets["MONGODB_PASSWORD"]
host = os.getenv("MONGODB_HOST") or st.secrets["MONGODB_HOST"]
DB_NAME = os.getenv("DB_NAME") or st.secrets["DB_NAME"]

username = quote_plus(username_raw)
password = quote_plus(password_raw)

MONGODB_URI = f"mongodb+srv://{username}:{password}@{host}/"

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
    print("MongoDB connection failed:", e)
    raise
