import os
from pathlib import Path

import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision


PROJECT_DIR = Path(__file__).resolve().parent
DATASET_PATH = PROJECT_DIR / "sign dataset"  
OUTPUT_PATH  = PROJECT_DIR / "data"           
MODEL_PATH   = PROJECT_DIR / "hand_landmarker.task"


NUM_HANDS = 2
FEATURES_PER_HAND = 21 * 3          
TARGET_LEN = NUM_HANDS * FEATURES_PER_HAND  
FRAME_STRIDE = 2                    
MIN_DET_CONF = 0.5
MIN_TRACK_CONF = 0.5

OUTPUT_PATH.mkdir(parents=True, exist_ok=True)


base_options = python.BaseOptions(model_asset_path=str(MODEL_PATH))
options = vision.HandLandmarkerOptions(
    base_options=base_options,
    num_hands=NUM_HANDS,
    min_hand_detection_confidence=MIN_DET_CONF,
    min_tracking_confidence=MIN_TRACK_CONF,
)
detector = vision.HandLandmarker.create_from_options(options)


def pack_landmarks(result) -> np.ndarray:
    vec = np.zeros((TARGET_LEN,), dtype=np.float32)

    if not result.hand_landmarks:
        return vec

    hands = []
    for i, hand_lms in enumerate(result.hand_landmarks):
        flat = []
        for lm in hand_lms:
            flat.extend([lm.x, lm.y, lm.z])
        flat = np.array(flat, dtype=np.float32)

        label = None
        if hasattr(result, "handedness") and result.handedness and len(result.handedness) > i:
            try:
                label = result.handedness[i][0].category_name  
            except Exception:
                label = None

        hands.append((label, flat))

  
    def sort_key(item):
        label, _ = item
        if label == "Left":
            return 0
        if label == "Right":
            return 1
        return 2

    hands.sort(key=sort_key)

  
    offset = 0
    for _, flat in hands[:NUM_HANDS]:
        L = min(len(flat), FEATURES_PER_HAND)
        vec[offset:offset + L] = flat[:L]
        offset += FEATURES_PER_HAND

    return vec


label_dirs = [d for d in DATASET_PATH.iterdir() if d.is_dir()]
if not label_dirs:
    raise FileNotFoundError(f"No label folders found inside: {DATASET_PATH}")

total_saved = 0

for label_dir in label_dirs:
    label = label_dir.name
    out_label_dir = OUTPUT_PATH / label
    out_label_dir.mkdir(parents=True, exist_ok=True)

    video_files = [p for p in label_dir.iterdir() if p.is_file() and p.suffix.lower() in [".mp4", ".mov", ".avi"]]
    print(f"\n[{label}] videos found: {len(video_files)}")

    saved_this_label = 0

    for video_path in video_files:
        cap = cv2.VideoCapture(str(video_path))
        if not cap.isOpened():
            print(f" Cannot open video: {video_path.name}")
            continue

        frame_idx = 0
        saved_this_video = 0

        while True:
            ret, frame = cap.read()
            if not ret:
                break

            
            if frame_idx % FRAME_STRIDE != 0:
                frame_idx += 1
                continue

            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

            result = detector.detect(mp_image)
            vec = pack_landmarks(result)

          
            if np.any(vec != 0):
                out_name = f"{video_path.stem}_{frame_idx}.npy"
                np.save(out_label_dir / out_name, vec)
                saved_this_label += 1
                saved_this_video += 1
                total_saved += 1

            frame_idx += 1

        cap.release()
        print(f"  {video_path.name}: saved {saved_this_video} frames")

print(f"\n Extraction complete. Total .npy saved: {total_saved}")