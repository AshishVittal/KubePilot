
from flask import Flask, jsonify
import hashlib

app = Flask(__name__)


@app.route("/", methods=["GET"])
def home():
    return jsonify({
        "project": "KubePilot",
        "message": "Welcome to KubePilot!",
        "status": "running"
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy"
    })


@app.route("/work", methods=["GET"])
def work():
    data = "KubePilot workload simulation"

    result = data.encode()

    for i in range(200000):
        result = hashlib.sha256(result).digest()

    return jsonify({
        "status": "work completed",
        "iterations": 200000,
        "result": result.hex()[:16]
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
