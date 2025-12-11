from flask import Flask, request, jsonify, send_from_directory
from flask_socketio import SocketIO
from tracking import create_tracking_link, save_gps
from database import init_db, get_tracking
import os

app = Flask(__name__, static_folder="static")
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route("/")
def admin_page():
    return send_from_directory("static", "index.html")

@app.route("/map")
def live_map():
    return send_from_directory("static", "map.html")

@app.route("/track")
def driver_page():
    return send_from_directory("static", "track.html")

@app.route("/api/tracking/create", methods=["POST"])
def create_track():
    data = request.json
    track_id, link = create_tracking_link(data)
    return jsonify({"track_id": track_id, "link": link})

@app.route("/api/gps", methods=["POST"])
def gps_update():
    data = request.json
    save_gps(data)
    socketio.emit("gps_update", data)
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    init_db()
    socketio.run(app, host="0.0.0.0", port=10000)
