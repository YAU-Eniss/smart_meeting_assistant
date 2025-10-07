from flask import Blueprint, jsonify
import os
import json
from collections import Counter

stats_bp = Blueprint('stats', __name__)

RESULTS_PATH = "data/results/transcription.json"


@stats_bp.route("/stats", methods=["GET"])
def get_stats():
    """
    Retourne des statistiques globales sur la transcription :
    - nombre de mots
    - nombre de phrases
    - top mots fréquents
    """

    if not os.path.exists(RESULTS_PATH):
        return jsonify({"error": "Aucun résultat de transcription trouvé"}), 404

    # Charger le texte transcrit
    with open(RESULTS_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    text = data.get("text", "")
    if not text.strip():
        return jsonify({"error": "Texte vide ou non disponible"}), 400

    # Analyse basique
    words = text.split()
    word_count = len(words)
    sentence_count = text.count('.') + text.count('!') + text.count('?')

    # Top 5 mots fréquents (hors mots trop courts)
    freq = Counter([w.lower().strip(".,!?") for w in words if len(w) > 3])
    top_words = freq.most_common(5)

    stats = {
        "word_count": word_count,
        "sentence_count": sentence_count,
        "top_words": top_words
    }

    return jsonify(stats)
