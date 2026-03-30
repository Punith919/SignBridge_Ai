from flask import Blueprint, request, jsonify
from . import models, utils
from .database import get_db, close_db

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/signup', methods=['POST'])
def signup():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No input data provided"}), 400

    full_name = data.get('full_name')
    email = data.get('email')
    password = data.get('password')
    confirm_password = data.get('confirm_password')

    if not full_name or not email or not password:
        return jsonify({"error": "full_name, email, and password are required"}), 400

    # Validate password strength
    is_valid, message = utils.validate_password(password)
    if not is_valid:
        return jsonify({"error": message}), 400
        
    # Check if passwords match
    if confirm_password and password != confirm_password:
        return jsonify({"error": "Passwords do not match."}), 400

    db = get_db()
    try:
        # Check if user already exists
        existing_user = db.query(models.User).filter(models.User.email == email).first()
        if existing_user:
            return jsonify({"error": "Email already registered"}), 400

        # Hash password and create new user
        hashed_pwd = utils.hash_password(password)
        new_user = models.User(
            full_name=full_name,
            email=email,
            password_hash=hashed_pwd
        )
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return jsonify({
            "id": new_user.id,
            "full_name": new_user.full_name,
            "email": new_user.email
        }), 201
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        close_db(db)


@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No input data provided"}), 400

    email = data.get('email')
    password = data.get('password')

    if not email or not password:
        return jsonify({"error": "email and password are required"}), 400

    db = get_db()
    try:
        user = db.query(models.User).filter(models.User.email == email).first()

        if not user or not utils.verify_password(password, user.password_hash):
            return jsonify({"error": "Invalid Credentials"}), 403

        return jsonify({
            "message": "Login successful",
            "user_id": user.id,
            "full_name": user.full_name,
            "email": user.email
        }), 200
    finally:
        close_db(db)


@auth_bp.route('/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    db = get_db()
    try:
        user = db.query(models.User).filter(models.User.id == user_id).first()
        if not user:
            return jsonify({"error": "User not found"}), 404

        return jsonify({
            "id": user.id,
            "full_name": user.full_name,
            "email": user.email
        }), 200
    finally:
        close_db(db)


@auth_bp.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    data = request.get_json()
    if not data:
        return jsonify({"error": "No input data provided"}), 400

    db = get_db()
    try:
        user = db.query(models.User).filter(models.User.id == user_id).first()
        if not user:
            return jsonify({"error": "User not found"}), 404

        if 'full_name' in data:
            user.full_name = data['full_name']
        if 'email' in data:
            user.email = data['email']
        if 'profile_photo' in data:
            user.profile_photo = data['profile_photo']

        db.commit()
        db.refresh(user)

        return jsonify({
            "id": user.id,
            "full_name": user.full_name,
            "email": user.email
        }), 200
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        close_db(db)

@auth_bp.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    db = get_db()
    try:
        user = db.query(models.User).filter(models.User.id == user_id).first()
        if not user:
            return jsonify({"error": "User not found"}), 404

        db.delete(user)
        db.commit()
        return jsonify({"message": "Account deleted successfully"}), 200
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        close_db(db)


@auth_bp.route('/profile/<int:user_id>', methods=['GET'])
def get_profile(user_id):
    db = get_db()
    try:
        # Check user_profiles table first
        profile = db.query(models.UserProfile).filter(models.UserProfile.user_id == user_id).first()
        if profile:
            return jsonify({
                "status": "success",
                "data": {
                    "user_id": profile.user_id,
                    "fullname": profile.fullname,
                    "email": profile.email,
                    "phone_number": profile.phone_number,
                    "date_of_birth": profile.date_of_birth
                }
            }), 200
        
        # Fallback to logandreg
        user = db.query(models.User).filter(models.User.id == user_id).first()
        if not user:
            return jsonify({"status": "error", "message": "User not found"}), 404
        
        return jsonify({
            "status": "success",
            "data": {
                "user_id": user.id,
                "fullname": user.full_name,
                "email": user.email,
                "phone_number": "",
                "date_of_birth": ""
            }
        }), 200
    finally:
        close_db(db)


@auth_bp.route('/profile/<int:user_id>', methods=['POST'])
def update_profile(user_id):
    data = request.get_json()
    if not data:
        return jsonify({"status": "error", "message": "No data provided"}), 400
    
    fullname = data.get('fullname')
    email = data.get('email')
    phone_number = data.get('phone_number', "")
    date_of_birth = data.get('date_of_birth', "")
    
    db = get_db()
    try:
        # Check if user exists first to get current fullname/email
        user = db.query(models.User).filter(models.User.id == user_id).first()
        if not user:
             return jsonify({"status": "error", "message": "User not found"}), 404

        # Sync with logandreg if name/email changed
        if fullname:
            user.full_name = fullname
        if email:
            user.email = email
        
        # Update or create entry in user_profiles
        profile = db.query(models.UserProfile).filter(models.UserProfile.user_id == user_id).first()
        
        if profile:
            if fullname:
                profile.fullname = fullname
            if email:
                profile.email = email
            profile.phone_number = phone_number
            profile.date_of_birth = date_of_birth
        else:
            # Create new profile
            new_profile = models.UserProfile(
                user_id=user_id,
                fullname=fullname or user.full_name,
                email=email or user.email,
                phone_number=phone_number,
                date_of_birth=date_of_birth
            )
            db.add(new_profile)
        
        db.commit()
        return jsonify({"status": "success", "message": "Profile updated successfully"}), 200
    except Exception as e:
        db.rollback()
        return jsonify({"status": "error", "message": f"Update failed: {str(e)}"}), 500
    finally:
        close_db(db)

@auth_bp.route('/forgot-password', methods=['POST'])
def forgot_password():
    # Placeholder logic
    data = request.get_json()
    email = data.get('email') if data else None
    return jsonify({"message": "If an account exists for this email, a reset link will be sent."}), 200
