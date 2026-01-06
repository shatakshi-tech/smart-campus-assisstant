from flask import Blueprint, jsonify, request

api = Blueprint("api", __name__)

@api.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

@api.route("/query", methods=["POST"])
def query():
    data = request.get_json()

    if not data or "question" not in data:
        return jsonify({"error": "question is required"}), 400

    return jsonify({
        "question": data["question"],
        "answer": "This will be answered by AI later"
    })
