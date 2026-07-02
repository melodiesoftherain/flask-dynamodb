from flask import Flask, render_template, request, jsonify
from uuid import uuid4
from config import table

app = Flask(__name__)


@app.route("/")
def index():

    response = table.scan()

    items = response.get("Items", [])

    return render_template("index.html", students=items)


@app.route("/create", methods=["POST"])
def create():

    data = request.json

    item = {
        "student_id": str(uuid4()),
        "name": data["name"],
        "email": data["email"],
        "department": data["department"]
    }

    table.put_item(Item=item)

    return jsonify({"success": True})


@app.route("/update/<student_id>", methods=["PUT"])
def update(student_id):

    data = request.json

    table.update_item(
        Key={
            "student_id": student_id
        },
        UpdateExpression="""
            SET
                #n=:n,
                email=:e,
                department=:d
        """,
        ExpressionAttributeNames={
            "#n": "name"
        },
        ExpressionAttributeValues={
            ":n": data["name"],
            ":e": data["email"],
            ":d": data["department"]
        }
    )

    return jsonify({"success": True})


@app.route("/delete/<student_id>", methods=["DELETE"])
def delete(student_id):

    table.delete_item(
        Key={
            "student_id": student_id
        }
    )

    return jsonify({"success": True})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
