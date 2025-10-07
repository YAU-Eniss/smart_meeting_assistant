from flask import Blueprint, jsonify
import os
import json

result_bp = Blueprint('result', __name__)

@result_bp.route("/results", methods=["GET"])
def get_results():
    result_path = "data/results/transcription.json"
    if not os.path.exists(result_path):
        return jsonify({"error": "Aucun résultat trouvé"}), 404

    with open(result_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return jsonify(data)
