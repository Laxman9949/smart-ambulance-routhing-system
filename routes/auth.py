from flask import Blueprint, request, jsonify
import jwt
import datetime
from models.user_model import find_user
from config import Config

auth = Blueprint('auth', __name__)

@auth.route('/login', methods=['POST'])
def login():
    data = request.json

    username = data.get('username')
    password = data.get('password')
    role = data.get('role')
    vehicle_id = data.get('vehicleId')

    user = find_user(username, password, role)

    if not user:
        return jsonify({"error": "Invalid credentials"}), 401

    token = jwt.encode({
        "user_id": user['id'],
        "role": role,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=5)
    }, Config.SECRET_KEY, algorithm="HS256")

    return jsonify({
        "message": "Login successful",
        "token": token,
        "user": {
            "username": username,
            "role": role,
            "vehicleId": vehicle_id
        }
    })