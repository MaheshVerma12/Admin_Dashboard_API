from flask import request, jsonify, Blueprint 
from flask_jwt_extended import jwt_required 
from services.license_service import LicenseService 

license_bp=Blueprint("license", __name__)

@license_bp.route("/licenses", methods=["GET"])
@jwt_required()
def fetch_licenses():
    try:
        page=int(request.args.get("page",1))
        per_page=int(request.args.get("page_number",10))
        return jsonify(LicenseService.fetch_paginated_data(page, per_page)), 200 
    
    except Exception as e:
        return jsonify({"error":str(e)}), 400 
    
@license_bp.route("/licenses/<int:license_id>", methods=["PUT"])
@jwt_required
def update_license(license_id):
    try:
        LicenseService.update_license(license_id, request.json)
        return jsonify({"message":"License Updated Successfully!"}), 200 
    
    except Exception as e:
        return jsonify({"error":str(e)}), 400 
    
@license_bp.route("/licenses/<int:license_id>", methods=["DELETE"])
@jwt_required
def delete_license(license_id):
    try:
        LicenseService.delete_license(license_id)
        return jsonify({"message":"License Deleted Successfully!"}), 200 
    
    except Exception as e:
        return jsonify({"error":str(e)}), 400 
        

