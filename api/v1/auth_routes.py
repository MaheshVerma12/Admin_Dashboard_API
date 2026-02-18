from flask import Blueprint, request, jsonify 
from flask_jwt_extended import (
    create_access_token,
    create_refresh_token,
    jwt_required,
    get_jwt_identity)
from services.auth_service import AuthService 

auth_bp=Blueprint("auth", __name__)

@auth_bp.route("/register", methods=["POST"])
def register_user():
    try:
        data=request.json 
        email=data["email"]
        password=data["password"] 
        AuthService.register(email=email, password=password)
        return jsonify({"message":"User registered successfully!"}), 201 
    except Exception as e:
        return jsonify({"error":str(e)}), 400 

@auth_bp.route("/login", methods=["POST"])
def login_user():
    data=request.json
    email=data["email"]
    password=data["password"]

    if not AuthService.authenticate(email=email, password=password):
        return jsonify({"msg":"Invalid credentials!"}), 401 
    
    access_token=create_access_token(identity=email)
    refresh_token=create_refresh_token(identity=email)

    return jsonify({
        "access_token":access_token,
        "refresh_token":refresh_token
    }), 200 

@auth_bp.route("/refresh", methods=["POST"])
@jwt_required(refresh=True)
def refresh_token():
    identity=get_jwt_identity()
    access_token=create_access_token(identity=identity)
    return jsonify({"access_token":access_token}), 200 
