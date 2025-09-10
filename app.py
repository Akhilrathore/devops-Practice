from flask import Flask, request, jsonify
from pymongo import MongoClient

app = Flask(__name__)

# Connect to MongoDB (make sure MongoDB is running on localhost:27017)
client = MongoClient("mongodb://localhost:27017/")
db = client["todo_db"]
collection = db["items"]

@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    data = request.get_json()

    item_name = data.get("itemName")
    item_desc = data.get("itemDescription")

    if not item_name or not item_desc:
        return jsonify({"message": "Item Name and Description are required"}), 400

    # Insert into MongoDB
    collection.insert_one({"itemName": item_name, "itemDescription": item_desc})

    return jsonify({"message": "To-Do item saved successfully!"}), 201

if __name__ == "__main__":
    app.run(debug=True)
