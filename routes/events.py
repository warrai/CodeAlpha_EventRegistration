from flask import Blueprint, jsonify, request
from firebase_config import db
from datetime import datetime

events_bp = Blueprint('events', __name__)

# Get all events
@events_bp.route('/events', methods=['GET'])
def get_events():
    events = db.collection('events').stream()
    result = []
    for event in events:
        data = event.to_dict()
        data['id'] = event.id
        result.append(data)
    return jsonify(result), 200

# Get single event
@events_bp.route('/events/<event_id>', methods=['GET'])
def get_event(event_id):
    event = db.collection('events').document(event_id).get()
    if not event.exists:
        return jsonify({'error': 'Event not found'}), 404
    data = event.to_dict()
    data['id'] = event.id
    return jsonify(data), 200

# Create event
@events_bp.route('/events', methods=['POST'])
def create_event():
    data = request.get_json()
    data['created_at'] = datetime.utcnow().isoformat()
    ref = db.collection('events').add(data)
    return jsonify({'message': 'Event created', 'id': ref[1].id}), 201