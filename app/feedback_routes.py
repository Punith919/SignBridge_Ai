from flask import Blueprint, request, jsonify
from . import models
from .database import get_db, close_db

feedback_bp = Blueprint('feedback', __name__)

@feedback_bp.route('/feedback', methods=['POST'])
def submit_feedback():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No input data provided"}), 400

    message = data.get('message')
    if not message:
        return jsonify({"error": "Message is required"}), 400

    user_id = data.get('user_id')
    user_name = data.get('user_name')
    email = data.get('email')
    category = data.get('category', 'Feedback')
    rating = data.get('rating', 5)

    db = get_db()
    try:
        new_feedback = models.Feedback(
            user_id=user_id,
            user_name=user_name,
            email=email,
            category=category,
            message=message,
            rating=rating
        )
        db.add(new_feedback)
        db.commit()
        db.refresh(new_feedback)

        return jsonify({
            "message": "Feedback submitted successfully",
            "id": new_feedback.id
        }), 201
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        close_db(db)

@feedback_bp.route('/feedback', methods=['GET'])
def get_feedback():
    db = get_db()
    try:
        feedbacks = db.query(models.Feedback).order_by(models.Feedback.created_at.desc()).all()
        result = []
        for f in feedbacks:
            result.append({
                "id": f.id,
                "user_name": f.user_name,
                "category": f.category,
                "message": f.message,
                "rating": f.rating,
                "created_at": f.created_at.isoformat() if f.created_at else None
            })
        return jsonify(result), 200
    finally:
        close_db(db)
