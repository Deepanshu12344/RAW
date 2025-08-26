from flask import jsonify, current_app
from models import User, db
import jwt, datetime

def success(message, **kwargs):
    return jsonify({"message": message, **kwargs}), 200

def error(message, code=400):
    return jsonify({"error": message}), code

def register_user(data):
    try: 
        name, email, password, role = data["name"], data["email"], data["password"], data["role"]

        if not all([name, email, password, role]):
            return jsonify({"error": "Missing Fields"}), 400
        
        if User.query.filter_by(email=email).first():
            return jsonify({"error": "User already exist"})
        
        new_user = User(name=name, email=email)
        new_user.set_password(password) 

        db.session.add(new_user)
        db.session.commit()

        return success("User registered successfully", user=new_user.name)
    
    except Exception as e:
        return jsonify({"error": e}), 500
    

def generate_token(user):
    payload = {
        "user_id": user.id,
        "email": user.email,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)
    }
    return jwt.encode(payload, current_app.config["SECRET_KEY"], algorithm="HS256")

def login_user(data):
    email, password = data.get("email"), data.get("password")
    if not email or not password:
        return error("Email and password are required")

    user = User.query.filter_by(email=email).first()
    if not user or not user.check_password(password):
        return error("Invalid credentials", code=401)

    token = generate_token(user)
    return success("Login successful", token=token, user=user.name)