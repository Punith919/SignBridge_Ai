from pathlib import Path
import json
import cv2
import numpy as np
import joblib

import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision



NUM_HANDS = 2
FEATURES_PER_HAND = 21 * 3
TARGET_LEN = NUM_HANDS * FEATURES_PER_HAND  

FRAME_STRIDE = 2          
MIN_CONF_FRAME = 0.40     
MIN_VALID_FRAMES = 8      



BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "sign_model.pkl"
TASK_PATH  = BASE_DIR / "hand_landmarker.task"

clf = joblib.load(MODEL_PATH)

base_options = python.BaseOptions(model_asset_path=str(TASK_PATH))
options = vision.HandLandmarkerOptions(
    base_options=base_options,
    num_hands=NUM_HANDS,
)
detector = vision.HandLandmarker.create_from_options(options)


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


def resolve_video_path(video_in: str) -> Path:
    """Resolve input to a real file path."""
    video_in = video_in.strip()
    if not video_in:
        return BASE_DIR / "sign_test_fixed.mp4"

    p = Path(video_in)
    if p.exists():
        return p

    p2 = BASE_DIR / video_in
    if p2.exists():
        return p2

    dataset_root = BASE_DIR / "sign dataset"
    if dataset_root.exists():
        matches = list(dataset_root.rglob(video_in))
        if matches:
            return matches[0]

    raise FileNotFoundError(f"Could not find video: {video_in}")



VIDEO_IN = input("Enter video path or name (example: accident_12.mp4): ").strip()
VIDEO_PATH = resolve_video_path(VIDEO_IN)

cap = cv2.VideoCapture(str(VIDEO_PATH))
if not cap.isOpened():
    raise FileNotFoundError(f"Could not open video: {VIDEO_PATH}")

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
    out = {
        "ok": False,
        "error": "not_enough_valid_frames",
        "label": None,
        "confidence": 0.0,
        "valid_frames": int(valid_frames),
        "total_frames": int(total_frames),
        "video": str(VIDEO_PATH),
    }
else:
    avg_probs = sum_probs / valid_frames
    idx = int(np.argmax(avg_probs))
    final_label = str(clf.classes_[idx])
    final_conf = float(avg_probs[idx])

    out = {
        "ok": True,
        "label": final_label,
        "confidence": round(final_conf, 4),
        "valid_frames": int(valid_frames),
        "total_frames": int(total_frames),
        "video": str(VIDEO_PATH),
    }

print(json.dumps(out, ensure_ascii=False))