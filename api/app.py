from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

API_BASE = "https://wecima.bar/api.php"
HEADERS = {
    "User-Agent": "okhttp/4.12.0",
    "X-App-Key": "sv_x9k2m7p4q8n3r6t1w5y0z",
    "X-App-Sig": "0de08ec6cd0526dcc699041ed8e6dfb3",
    "X-App-Chk": "cebe2159",
    "X-Device-ID": "3b29c9ef4e872d8a",
    "X-Device-Name": "Samsung SM-S901B"
}

@app.route('/api/<action>', methods=['GET'])
def proxy(action):
    params = request.args.to_dict()
    params['action'] = action
    
    try:
        r = requests.get(API_BASE, headers=HEADERS, params=params, timeout=15)
        return jsonify(r.json())
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ⚠️ السطر ده هو اللي Vercel بيدور عليه
application = app
