from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "time": datetime.utcnow().isoformat() + "Z"})

@app.post("/api/echo")
def echo():
    data = request.get_json(force=True) or {}
    return jsonify({"received": data.get("text", "")})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)