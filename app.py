import os
from flask import Flask, jsonify, request

from src.logger import read_logs
from src.model import model_load, model_predict, model_train
from src.monitoring import evaluate_drift

app = Flask(__name__)


@app.route("/", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "AAVAIL Revenue Forecasting API"})


@app.route("/predict", methods=["GET", "POST"])
def predict():
    payload = request.get_json(silent=True) or request.args.to_dict()
    if not payload:
        return jsonify({"error": "No input payload provided."}), 400

    required_fields = ("year", "month", "day")
    missing = [f for f in required_fields if f not in payload]
    if missing:
        return jsonify({"error": f"Missing required fields: {missing}"}), 400

    country = payload.get("country", "all")
    test_mode = str(payload.get("test", "false")).lower() == "true"

    try:
        result = model_predict(
            country=str(country),
            year=str(payload["year"]),
            month=str(payload["month"]),
            day=str(payload["day"]),
            test=test_mode,
        )
        return jsonify(result), 200
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400
    except Exception as exc:
        return jsonify({"error": f"Prediction failed: {exc}"}), 500


@app.route("/train", methods=["POST"])
def train():
    payload = request.get_json(silent=True) or {}
    test_mode = str(payload.get("test", "false")).lower() == "true"
    try:
        summary = model_train(test=test_mode)
        return jsonify({"status": "trained", "metrics": summary}), 200
    except Exception as exc:
        return jsonify({"error": f"Training failed: {exc}"}), 500


@app.route("/logs", methods=["GET"])
def logs():
    log_type = request.args.get("type", "predict")
    test_mode = request.args.get("test", "false").lower() == "true"
    try:
        entries = read_logs(log_type=log_type, test=test_mode)
        return jsonify({"log_type": log_type, "count": len(entries), "entries": entries}), 200
    except ValueError as exc:
        return jsonify({"error": str(exc)}), 400


@app.route("/monitoring", methods=["GET"])
def monitoring():
    country = request.args.get("country", "all")
    test_mode = request.args.get("test", "false").lower() == "true"
    report = evaluate_drift(country=country, test=test_mode)
    return jsonify(report), 200


if __name__ == "__main__":
    model_load(test=False)
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port, debug=False)
