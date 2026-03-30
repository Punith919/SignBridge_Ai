import os
from pathlib import Path
import cv2
import numpy as np
import joblib
from collections import deque, Counter

import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision


CONF_THRESHOLD = 0.65        
QUEUE_LEN = 15                
MIN_STREAK = 5                
HOLD_FRAMES = 12              
NO_HAND_RESET_FRAMES = 10     


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "sign_model.pkl"
TASK_PATH = BASE_DIR / "hand_landmarker.task"


NUM_HANDS = 2
FEATURES_PER_HAND = 21 * 3
TARGET_LEN = NUM_HANDS * FEATURES_PER_HAND  # 126


clf = joblib.load(MODEL_PATH)


base_options = python.BaseOptions(model_asset_path=str(TASK_PATH))
options = vision.HandLandmarkerOptions(
    base_options=base_options,
    num_hands=NUM_HANDS
)
detector = vision.HandLandmarker.create_from_options(options)

def pack_landmarks(result) -> np.ndarray:
    """
    Returns fixed-length (126,) float32 vector.
    Pads zeros if 1 hand / no hand.
    Order: first NUM_HANDS hands as detected.
    """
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
    """
    Accepts:
    - filename like 'accident_12.mp4'
    - relative path like 'videos/accident_12.mp4'
    - absolute path
    Also searches inside 'sign dataset/' if not found.
    """
    video_in = video_in.strip()
    if not video_in:
        return BASE_DIR / "fine_1.mp4"  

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

print(f"Running prediction on: {VIDEO_PATH}")
print("Press 'q' to quit.")

cap = cv2.VideoCapture(str(VIDEO_PATH))
if not cap.isOpened():
    raise FileNotFoundError(f"Could not open video: {VIDEO_PATH}")


pred_queue = deque(maxlen=QUEUE_LEN)

stable_label = "..."
stable_conf = 0.0
hold_count = 0

streak_label = None
streak_count = 0

no_hand_count = 0  


while True:
    ret, frame = cap.read()
    if not ret:
        break

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
    result = detector.detect(mp_image)

    feats = pack_landmarks(result)

   
    if not np.any(feats != 0):
        pred_queue.append("...")
        no_hand_count += 1
        conf = 0.0
        pred = "..."
    else:
        no_hand_count = 0

        probs = clf.predict_proba(feats.reshape(1, -1))[0]
        idx = int(np.argmax(probs))
        conf = float(probs[idx])
        pred = str(clf.classes_[idx])

        
        if conf < CONF_THRESHOLD:
            pred = "..."
            pred_queue.append("...")
        else:
            pred_queue.append(pred)

  
    if no_hand_count >= NO_HAND_RESET_FRAMES:
        stable_label = "..."
        stable_conf = 0.0
        hold_count = 0
        streak_label = None
        streak_count = 0

   
    valid = [x for x in pred_queue if x != "..."]
    voted = Counter(valid).most_common(1)[0][0] if valid else "..."

   
    if voted != "..." and voted == streak_label:
        streak_count += 1
    else:
        streak_label = voted
        streak_count = 1

    
    if hold_count > 0:
        hold_count -= 1
    else:
        if streak_label != "..." and streak_count >= MIN_STREAK:
            stable_label = streak_label
            stable_conf = conf  
            hold_count = HOLD_FRAMES

    
    cv2.putText(frame, f"Prediction: {stable_label}", (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1.4, (0, 255, 0), 3, cv2.LINE_AA)
    cv2.putText(frame, f"Conf: {stable_conf:.2f}", (20, 95),
                cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 255, 0), 2, cv2.LINE_AA)

    cv2.imshow("Sign Prediction (Video)", frame)
    if (cv2.waitKey(1) & 0xFF) == ord("q"):
        break


pred_queue.clear()
stable_label = "..."
stable_conf = 0.0

cap.release()
cv2.destroyAllWindows()
print("Video ended.")