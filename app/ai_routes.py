import os
from flask import Blueprint, request, jsonify
from werkzeug.utils import secure_filename
from .ai_utils import predict_video
import uuid

ai_bp = Blueprint('ai', __name__)

# Configure uploads folder
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

ALLOWED_EXTENSIONS = {'mp4', 'avi', 'mov', 'mkv'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@ai_bp.route('/predict', methods=['POST'])
def predict_sign():
    # Check if a file was sent
    if 'file' not in request.files:
        return jsonify({"ok": False, "error": "no_file_part"}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        return jsonify({"ok": False, "error": "no_selected_file"}), 400
    
    if file and allowed_file(file.filename):
        # Generate a unique filename to avoid collisions
        filename = f"{uuid.uuid4()}_{secure_filename(file.filename)}"
        filepath = os.path.join(UPLOAD_FOLDER, filename)
        file.save(filepath)
        
        try:
            # Run the prediction
            result = predict_video(filepath)
            
            # Optionally remove the video after processing
            if os.path.exists(filepath):
                 os.remove(filepath)
            
            # Add status field for consistency
            if result.get("ok"):
                result["status"] = "success"
            else:
                result["status"] = "error"
                
            return jsonify(result), 200
        except Exception as e:
            # Cleanup on error
            if os.path.exists(filepath):
                 os.remove(filepath)
            return jsonify({"ok": False, "error": str(e), "status": "error"}), 500
    else:
        return jsonify({"ok": False, "error": "file_type_not_allowed"}), 400
