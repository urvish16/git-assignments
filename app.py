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


@app.route("/todo")
def todo():
    return render_template("todo.html")


@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    try:
        item_name        = request.form.get("itemName")
        item_description = request.form.get("itemDescription")

        todo = {
            "itemName":        item_name,
            "itemDescription": item_description
        }

        db = get_db()
        db["todos"].insert_one(todo)

        return redirect(url_for("index"))

    except PyMongoError as e:
        return jsonify({"error": str(e)}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
