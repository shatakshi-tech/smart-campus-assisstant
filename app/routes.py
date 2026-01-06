from flask import Blueprint, jsonify, request
from flask_jwt_extended import create_access_token, jwt_required

from app.services.ai_service import answer_question

api = Blueprint("api", __name__)


@api.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


@api.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    if not data or "username" not in data:
        return jsonify({"error": "username required"}), 400

    token = create_access_token(identity=data["username"])
    return jsonify({"token": token}), 200


@api.route("/query", methods=["POST"])
@jwt_required()
def query():
    data = request.get_json()

    if not data or "question" not in data:
        return jsonify({"error": "question is required"}), 400

    answer = answer_question(data["question"])

    return jsonify({
        "question": data["question"],
        "answer": answer
    }), 200
