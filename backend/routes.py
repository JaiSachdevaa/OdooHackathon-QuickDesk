from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, jwt_required
from models import db, User, Task

main = Blueprint('main', __name__)

@main.route('/')
def home():
    return jsonify({"message": "Welcome to Quick Desk Backend!"})

@main.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    if User.query.filter_by(username=data['username']).first():
        return jsonify({"error": "User already exists"}), 409

    hashed = generate_password_hash(data['password'])
    new_user = User(username=data['username'], password=hashed)
    db.session.add(new_user)
    db.session.commit()
    return jsonify({"message": "User created!"}), 201

@main.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    user = User.query.filter_by(username=data['username']).first()

    if not user or not check_password_hash(user.password, data['password']):
        return jsonify({"error": "Invalid credentials"}), 401

    token = create_access_token(identity=user.username)
    return jsonify({"token": token})

@main.route('/tasks', methods=['GET'])
@jwt_required()
def get_tasks():
    tasks = Task.query.all()
    return jsonify([{
        "id": t.id,
        "title": t.title,
        "description": t.description,
        "assigned_to": t.assigned_to
    } for t in tasks])

@main.route('/tasks', methods=['POST'])
@jwt_required()
def create_task():
    data = request.get_json()
    task = Task(
        title=data['title'],
        description=data['description'],
        assigned_to=data['assigned_to']
    )
    db.session.add(task)
    db.session.commit()
    return jsonify({"message": "Task created!"}), 201
