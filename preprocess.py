import cv2
import numpy as np
import os
import mediapipe as mp

# -----------------------------
# CONFIG
# -----------------------------
DATA_PATH = "dataset"
OUTPUT_PATH = "processed"
sequence_length = 30

# -----------------------------
# MEDIAPIPE SETUP
# -----------------------------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    min_detection_confidence=0.5,
    max_num_hands=1
)

# -----------------------------
# EXTRACT HAND KEYPOINTS
# -----------------------------
def extract_keypoints(results):
    if results.multi_hand_landmarks:
        hand = results.multi_hand_landmarks[0]
        return np.array([[lm.x, lm.y, lm.z] for lm in hand.landmark]).flatten()
    return np.zeros(63)

# -----------------------------
# CREATE OUTPUT FOLDER
# -----------------------------
os.makedirs(OUTPUT_PATH, exist_ok=True)

total_videos = 0
saved_videos = 0

# -----------------------------
# PROCESS DATASET
# -----------------------------
for label in os.listdir(DATA_PATH):
    label_path = os.path.join(DATA_PATH, label)

    if not os.path.isdir(label_path):
        continue

    output_label_path = os.path.join(OUTPUT_PATH, label)
    os.makedirs(output_label_path, exist_ok=True)

    videos = [v for v in os.listdir(label_path)
              if v.lower().endswith((".mp4", ".avi", ".mov"))]

    print(f"\n📂 Label: {label} | Videos: {len(videos)}")

    for i, video in enumerate(videos, 1):
        video_path = os.path.join(label_path, video)
        print(f"▶ Processing ({i}/{len(videos)}): {video}")

        cap = cv2.VideoCapture(video_path)

        if not cap.isOpened():
            print("   ❌ Could not open video")
            continue

        sequence = []
        frame_count = 0

        while len(sequence) < sequence_length:
            ret, frame = cap.read()
            if not ret:
                break

            frame_count += 1

            image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = hands.process(image)

            keypoints = extract_keypoints(results)
            sequence.append(keypoints)

        cap.release()

        # -----------------------------
        # SAVE DATA
        # -----------------------------
        if len(sequence) >= 10:
            # pad if too short
            while len(sequence) < sequence_length:
                sequence.append(sequence[-1])

            sequence = np.array(sequence)

            filename = os.path.splitext(video)[0]
            save_path = os.path.join(output_label_path, filename)

            np.save(save_path, sequence)

            print(f"   ✅ Saved ({len(sequence)} frames)")
            saved_videos += 1
        else:
            print(f"   ⚠ Skipped (only {len(sequence)} frames)")

        total_videos += 1

# -----------------------------
# SUMMARY
# -----------------------------
print("\n🎯 PREPROCESSING COMPLETE")
print(f"Total videos processed: {total_videos}")
print(f"Successfully saved: {saved_videos}")
