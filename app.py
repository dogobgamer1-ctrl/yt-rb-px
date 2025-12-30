import os
import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

# Your provided API Key
API_KEY = "AIzaSyCVii_Xp85EZBxoKE0WAPYedjXzOzqt-aY"

@app.route('/subs', methods=['GET'])
def get_subs():
    channel_id = request.args.get('id')
    if not channel_id:
        return jsonify({"error": "No channel ID provided"}), 400

    # This calls the official YouTube API
    url = f"https://www.googleapis.com/youtube/v3/channels?part=statistics&id={channel_id}&key={API_KEY}"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        if "items" in data and len(data["items"]) > 0:
            sub_count = data["items"][0]["statistics"]["subscriberCount"]
            return jsonify({"subscriberCount": sub_count})
        else:
            return jsonify({"error": "Channel not found"}), 404
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)