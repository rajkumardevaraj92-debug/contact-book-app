from flask import Flask, request, jsonify

app = Flask(__name__)

contacts = []

@app.route("/contacts", methods=["GET"])
def get_contacts():
    return jsonify(contacts)

@app.route("/contacts", methods=["POST"])
def add_contact():
    data = request.json
    contacts.append(data)
    return {"message": "Contact added"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)