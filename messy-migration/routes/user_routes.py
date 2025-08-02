from flask import Blueprint, request, jsonify
from db import cursor, conn
from models import hash_password, validate_user_data
from utils.response import success, error

user_bp = Blueprint('user_routes', __name__)

@user_bp.route('/users', methods=['GET'])
def get_all_users():
    cursor.execute("SELECT id, name, email FROM users")
    users = cursor.fetchall()
    return success(users)

@user_bp.route('/user/<int:user_id>', methods=['GET'])
def get_user(user_id):
    cursor.execute("SELECT id, name, email FROM users WHERE id = ?", (user_id,))
    user = cursor.fetchone()
    if user:
        return success(user)
    return error("User not found", 404)

@user_bp.route('/users', methods=['POST'])
def create_user():
    try:
        data = request.get_json()
        if not validate_user_data(data):
            return error("Missing name, email or password")
        
        hashed_password = hash_password(data['password'])
        cursor.execute("INSERT INTO users (name, email, password) VALUES (?, ?, ?)",
                       (data['name'], data['email'], hashed_password))
        conn.commit()
        return success(message="User created")
    except Exception as e:
        return error(f"Internal server error: {str(e)}", 500)

@user_bp.route('/user/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    try:
        data = request.get_json()
        name = data.get('name')
        email = data.get('email')

        if not name or not email:
            return error("Name and email required")

        cursor.execute("UPDATE users SET name = ?, email = ? WHERE id = ?", (name, email, user_id))
        conn.commit()
        return success(message="User updated")
    except Exception as e:
        return error(f"Update failed: {str(e)}", 500)

@user_bp.route('/user/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
    conn.commit()
    return success(message=f"User {user_id} deleted")

@user_bp.route('/search', methods=['GET'])
def search_users():
    name = request.args.get('name')
    if not name:
        return error("Please provide a name to search")
    
    cursor.execute("SELECT id, name, email FROM users WHERE name LIKE ?", ('%' + name + '%',))
    users = cursor.fetchall()
    return success(users)

@user_bp.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()
        email = data.get('email')
        password = data.get('password')

        if not email or not password:
            return error("Email and password are required")

        hashed_password = hash_password(password)
        cursor.execute("SELECT id FROM users WHERE email = ? AND password = ?", (email, hashed_password))
        user = cursor.fetchone()

        if user:
            return success({"user_id": user[0]}, message="Login successful")
        return error("Invalid email or password", 401)
    except Exception as e:
        return error(f"Login failed: {str(e)}", 500)
