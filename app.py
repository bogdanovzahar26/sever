from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

KEYS_FILE = "keys.json"
USED_FILE = "used_keys.json"

def load(path):
    if not os.path.exists(path):
        return []
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def save(path, data):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

@app.route("/validate", methods=["POST"])
def validate():
    data = request.json
    key = data.get("key")

    keys = load(KEYS_FILE)
    used = load(USED_FILE)

    if key not in keys or key in used:
        return jsonify({"status": "invalid"})

    # определяем тариф
    if key.startswith("ULT1-"):
        plan = "ULT1"
    elif key.startswith("ULT2-"):
        plan = "ULT2"
    elif key.startswith("ULT3-"):
        plan = "ULT3"
    else:
        return jsonify({"status": "invalid"})

    used.append(key)
    save(USED_FILE, used)

    return jsonify({"status": "ok", "plan": plan})

@app.route("/add_key", methods=["POST"])
def add_key():
    data = request.json
    key = data.get("key")

    keys = load(KEYS_FILE)
    if key not in keys:
        keys.append(key)
        save(KEYS_FILE, keys)

    return jsonify({"status": "added"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
