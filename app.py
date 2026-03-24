from flask import Flask, request, jsonify
from flask_cors import CORS
import json

app = Flask(__name__)
CORS(app)

# Load JSON file
with open("data.json", "r") as file:
    data = json.load(file)

def find_answer(user_input):
    user_input = user_input.lower()
    for item in data:
        if user_input in item["question"].lower():
            return item["answer"]
    return "Sorry, I don't understand."

@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")
    return jsonify({"reply": find_answer(user_input)})

if __name__ == "__main__":
    app.run(debug=True)
