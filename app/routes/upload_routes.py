from flask import Blueprint, request, jsonify
import os

upload_bp = Blueprint('upload', __name__)

UPLOAD_FOLDER = "data/uploads"

@upload_bp.route("/upload", methods=["POST"])
def upload_file():
    if "file" not in request.files:
        return jsonify({"error": "Aucun fichier envoyé"}), 400

    file = request.files["file"]
    filename = file.filename
    save_path = os.path.join(UPLOAD_FOLDER, filename)
    file.save(save_path)

    return jsonify({"message": f"Fichier {filename} enregistré avec succès!"})
