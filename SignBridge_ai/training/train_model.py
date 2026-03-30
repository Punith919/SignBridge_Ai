import os
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import joblib

DATA_PATH = "data"
MODEL_PATH = "model/sign_model.pkl"

TARGET_LEN = 126   

X = []
y = []

labels = [d for d in os.listdir(DATA_PATH) if os.path.isdir(os.path.join(DATA_PATH, d))]

for label in labels:
    label_path = os.path.join(DATA_PATH, label)

    for file in os.listdir(label_path):
        if not file.endswith(".npy"):
            continue

        file_path = os.path.join(label_path, file)

        landmarks = np.load(file_path).flatten()

        if landmarks.size == 0:
            continue

        if landmarks.shape[0] < TARGET_LEN:
            landmarks = np.pad(landmarks, (0, TARGET_LEN - landmarks.shape[0]))
        elif landmarks.shape[0] > TARGET_LEN:
            landmarks = landmarks[:TARGET_LEN]

        X.append(landmarks)
        y.append(label)

X = np.array(X, dtype=np.float32)
y = np.array(y)

print("Total samples:", len(X))
print("Feature length:", X.shape[1])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = RandomForestClassifier(n_estimators=300, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

accuracy = model.score(X_test, y_test)
print("Model Accuracy:", accuracy)

os.makedirs("model", exist_ok=True)
joblib.dump(model, MODEL_PATH)

print("Model Saved Successfully!")