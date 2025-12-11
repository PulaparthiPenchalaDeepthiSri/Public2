import uuid
from database import save_tracking

BASE_URL = "https://yourapp.onrender.com"

def create_tracking_link(data):
    track_id = uuid.uuid4().hex[:8]
    link = f"{BASE_URL}/track?id={track_id}"
    save_tracking(track_id, data)
    return track_id, link

def save_gps(data):
    print("GPS Received:", data)
