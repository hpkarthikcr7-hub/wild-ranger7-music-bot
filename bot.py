from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

bot_status = "stopped"
current_song = None

@app.route("/")
def home():
    return "Wild Ranger7 Music Bot Online!"

@app.route("/status")
def status():
    return jsonify({
        "bot": "Wild Ranger7 Music Bot",
        "server": "online",
        "music": bot_status,
        "song": current_song
    })

@app.route("/play", methods=["POST"])
def play():
    global bot_status, current_song
    data = request.get_json(silent=True) or {}
    current_song = data.get("song", "YouTube music")
    bot_status = "playing"
    return jsonify({
        "message": "Play command received",
        "song": current_song,
        "status": bot_status
    })

@app.route("/pause", methods=["POST"])
def pause():
    global bot_status
    bot_status = "paused"
    return jsonify({"status": bot_status})

@app.route("/stop", methods=["POST"])
def stop():
    global bot_status, current_song
    bot_status = "stopped"
    current_song = None
    return jsonify({"status": bot_status})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
