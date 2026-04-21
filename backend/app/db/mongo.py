import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))
db = client[os.getenv("MONGO_DB")]

forms_col = db["form_instances"]
documents_col = db["documents"]
audit_col = db["audit_logs"]