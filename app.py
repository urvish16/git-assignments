import json
from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient
from pymongo.errors import PyMongoError

app = Flask(__name__)

MONGO_URI = "mongodb+srv://<username>:<password>@cluster0.mongodb.net/?retryWrites=true&w=majority"

def get_db():
    client = MongoClient(MONGO_URI)
    return client["todo_db"]


@app.route("/api")
def api():
    with open("data.json", "r") as f:
        data = json.load(f)
    return jsonify(data)


@app.route("/")
def index():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)
