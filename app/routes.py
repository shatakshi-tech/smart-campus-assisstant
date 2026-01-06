from flask import Blueprint, jsonify, request
from app.services.ai_service import answer_question

api = Blueprint("api", __name__)

@api.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

@api.route("/query", methods=["POST"])
def query():
    data = request.get_json()

    if not data or "question" not in data:
        return jsonify({"error": "question is required"}), 400

    answer = answer_question(data["question"])

    return jsonify({
        "question": data["question"],
        "answer": answer
})


