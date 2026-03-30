import os
import cv2
import numpy as np
import joblib
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
from pathlib import Path

# Constants
NUM_HANDS = 2
FEATURES_PER_HAND = 21 * 3
TARGET_LEN = NUM_HANDS * FEATURES_PER_HAND  
FRAME_STRIDE = 2          
MIN_CONF_FRAME = 0.40     
MIN_VALID_FRAMES = 8      

# Paths
BASE_DIR = Path(__file__).resolve().parent.parent
AI_DIR = BASE_DIR / "SignBridge_ai"
MODEL_PATH = AI_DIR / "model" / "sign_model.pkl"
TASK_PATH  = AI_DIR / "hand_landmarker.task"

# Global indicators to avoid reloading if not needed (optional optimization)
_clf = None
_detector = None

def get_ai_resources():
    global _clf, _detector
    if _clf is None:
        if not MODEL_PATH.exists():
            raise FileNotFoundError(f"Model not found at {MODEL_PATH}")
        _clf = joblib.load(MODEL_PATH)
    
    if _detector is None:
        if not TASK_PATH.exists():
            raise FileNotFoundError(f"Task file not found at {TASK_PATH}")
        base_options = python.BaseOptions(model_asset_path=str(TASK_PATH))
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            num_hands=NUM_HANDS,
        )
        _detector = vision.HandLandmarker.create_from_options(options)
    
    return _clf, _detector

def pack_landmarks(result) -> np.ndarray:
    """Return fixed-length 126 vector (float32)."""
    vec = np.zeros((TARGET_LEN,), dtype=np.float32)
    if not result.hand_landmarks:
        return vec

    all_vals = []
    for hand_lms in result.hand_landmarks[:NUM_HANDS]:
        for lm in hand_lms:
            all_vals.extend([lm.x, lm.y, lm.z])

    all_vals = np.asarray(all_vals, dtype=np.float32)
    n = min(len(all_vals), TARGET_LEN)
    vec[:n] = all_vals[:n]
    return vec

def predict_video(video_path: str):
    """Predict sign from a video file."""
    clf, detector = get_ai_resources()
    
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        return {"ok": False, "error": "could_not_open_video"}

    sum_probs = None
    valid_frames = 0
    total_frames = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break
        total_frames += 1

        if FRAME_STRIDE > 1 and (total_frames % FRAME_STRIDE != 0):
            continue

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        result = detector.detect(mp_image)

        feats = pack_landmarks(result)
        if not np.any(feats != 0):
            continue  

        probs = clf.predict_proba(feats.reshape(1, -1))[0]
        top_conf = float(np.max(probs))

        if top_conf < MIN_CONF_FRAME:
            continue  

        if sum_probs is None:
            sum_probs = probs.copy()
        else:
            sum_probs += probs

        valid_frames += 1

    cap.release()

    if sum_probs is None or valid_frames < MIN_VALID_FRAMES:
        return {
            "ok": False,
            "error": "not_enough_valid_frames",
            "label": None,
            "confidence": 0.0,
            "valid_frames": int(valid_frames),
            "total_frames": int(total_frames)
        }
    else:
        avg_probs = sum_probs / valid_frames
        idx = int(np.argmax(avg_probs))
        final_label = str(clf.classes_[idx])
        final_conf = float(avg_probs[idx])

        return {
            "ok": True,
            "label": final_label,
            "confidence": round(final_conf, 4),
            "valid_frames": int(valid_frames),
            "total_frames": int(total_frames)
        }
