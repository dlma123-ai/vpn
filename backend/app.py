from flask import Flask, request, jsonify
from uuid import uuid4
import json
import os
from datetime import datetime
from threading import Lock

app = Flask(__name__)
DATA_FILE = os.path.join(os.path.dirname(__file__), 'users.json')
_lock = Lock()

# ensure file exists
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump([], f, ensure_ascii=False, indent=2)

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({"ok": True}), 200

@app.route('/api/users', methods=['GET'])
def list_users():
    with _lock:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            users = json.load(f)
    return jsonify(users), 200

@app.route('/api/users', methods=['POST'])
def create_user():
    payload = request.get_json(force=True) or {}
    user = {
        "id": str(uuid4()),
        "createdAt": datetime.utcnow().isoformat() + 'Z',
        **payload
    }
    with _lock:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            users = json.load(f)
        users.append(user)
        with open(DATA_FILE, 'w', encoding='utf-8') as f:
            json.dump(users, f, ensure_ascii=False, indent=2)
    return jsonify(user), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 3000)))
