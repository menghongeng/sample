import os
from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "EV Battery Backend is running"})

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json(silent=True) or {}

    soc_start = float(data.get("soc_start", 0))
    soc_end = float(data.get("soc_end", 0))
    fast_charge = bool(data.get("fast_charge", False))

    score = 100
    if soc_start > 80:
        score -= 15
    if soc_end < 20:
        score -= 15
    if fast_charge:
        score -= 20

    risk = "Low"
    if score < 70:
        risk = "Medium"
    if score < 50:
        risk = "High"

    return jsonify({
        "battery_score": score,
        "risk": risk,
        "advice": "Keep battery between 20% and 80% when possible."
    })

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
