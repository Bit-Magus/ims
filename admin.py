from pymongo import MongoClient
import base64

client = MongoClient("mongodb://localhost:27017/")
db = client["ecommerce"]
admin_collection = db["admin"]

admin_data = {
    "_id": "admin",  # Use a fixed _id so there's always only one admin
    "password": base64.b64encode("Admin@123".encode("utf-8")).decode("utf-8")  # store encoded password
}

admin_collection.replace_one({"_id": "admin"}, admin_data, upsert=True)
print("Admin credentials saved/updated.")
