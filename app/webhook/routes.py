from flask import Blueprint, jsonify, request
from app.extensions import events_collection
from datetime import datetime , timezone

webhook = Blueprint('Webhook', __name__, url_prefix='/webhook')

@webhook.route('/receiver', methods=["POST"])
def receiver():
    print("Webhook Recieved")
    github_event = request.headers.get("X-GitHub-Event")
    payload = request.json

    event_doc = {
        "event_type": github_event,
        "payload": payload,
        "received_at": datetime.now(timezone.utc)
    }

    events_collection.insert_one(event_doc)    

    print("Stored event:", event_doc)

    return jsonify({"status": "Stored"}), 200
