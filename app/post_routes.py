from flask import Blueprint, request, jsonify
from . import models
from .database import get_db, close_db

posts_bp = Blueprint('posts', __name__, url_prefix='/posts')


@posts_bp.route('/', methods=['GET'])
def get_posts():
    db = get_db()
    try:
        posts = db.query(models.Post).all()
        result = []
        for post in posts:
            result.append({
                "id": post.id,
                "user_id": post.user_id,
                "user_name": post.user_name,
                "title": post.title,
                "content": post.content,
                "category": post.category,
                "likes_count": post.likes_count,
                "created_at": post.created_at.isoformat() if post.created_at else None
            })
        return jsonify(result), 200
    finally:
        close_db(db)


@posts_bp.route('/', methods=['POST'])
def create_post():
    data = request.get_json()
    if not data:
        return jsonify({"error": "No input data provided"}), 400

    required_fields = ['title', 'content', 'category', 'user_id', 'user_name']
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"'{field}' is required"}), 400

    db = get_db()
    try:
        new_post = models.Post(
            user_id=data['user_id'],
            user_name=data['user_name'],
            title=data['title'],
            content=data['content'],
            category=data['category'],
            likes_count=0
        )
        db.add(new_post)
        db.commit()
        db.refresh(new_post)

        return jsonify({
            "id": new_post.id,
            "user_id": new_post.user_id,
            "user_name": new_post.user_name,
            "title": new_post.title,
            "content": new_post.content,
            "category": new_post.category,
            "likes_count": new_post.likes_count,
            "created_at": new_post.created_at.isoformat() if new_post.created_at else None
        }), 201
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        close_db(db)


@posts_bp.route('/<int:post_id>', methods=['DELETE'])
def delete_post(post_id):
    db = get_db()
    try:
        post = db.query(models.Post).filter(models.Post.id == post_id).first()
        if not post:
            return jsonify({"error": f"Post with id {post_id} not found"}), 404

        db.delete(post)
        db.commit()
        return jsonify({"message": "Post successfully deleted"}), 200
    except Exception as e:
        db.rollback()
        return jsonify({"error": str(e)}), 500
    finally:
        close_db(db)
