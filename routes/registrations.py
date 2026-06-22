from flask import Blueprint, jsonify, request
from firebase_config import db
from datetime import datetime

registrations_bp = Blueprint('registrations', __name__)

# Register for an event
@registrations_bp.route('/events/<event_id>/register', methods=['POST'])
def register(event_id):
    data = request.get_json()
    event = db.collection('events').document(event_id).get()
    if not event.exists:
        return jsonify({'error': 'Event not found'}), 404
    registration = {
        'user_id': data.get('user_id'),
        'user_name': data.get('user_name'),
        'event_id': event_id,
        'status': 'confirmed',
        'registered_at': datetime.utcnow().isoformat()
    }
    ref = db.collection('registrations').add(registration)
    return jsonify({'message': 'Registration successful', 'id': ref[1].id}), 201

# View user registrations
@registrations_bp.route('/users/<user_id>/registrations', methods=['GET'])
def get_user_registrations(user_id):
    regs = db.collection('registrations').where('user_id', '==', user_id).stream()
    result = []
    for reg in regs:
        data = reg.to_dict()
        data['id'] = reg.id
        result.append(data)
    return jsonify(result), 200

# Cancel registration
@registrations_bp.route('/registrations/<reg_id>', methods=['DELETE'])
def cancel_registration(reg_id):
    ref = db.collection('registrations').document(reg_id)
    if not ref.get().exists:
        return jsonify({'error': 'Registration not found'}), 404
    ref.delete()
    return jsonify({'message': 'Registration cancelled'}), 200
    