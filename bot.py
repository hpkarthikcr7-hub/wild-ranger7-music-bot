
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Wild Ranger7 Music Bot Online!"

@app.route("/status")
def status():
    return jsonify({
        "bot": "Wild Ranger7 Music Bot",
        "server": "online"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
