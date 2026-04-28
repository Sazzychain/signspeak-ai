import cv2
import numpy as np
import mediapipe as mp
from tensorflow.keras.models import load_model
from voice import speak
import time

# Load model
model = load_model("new_model.h5")
labels = open("labels.txt").read().splitlines()

# MediaPipe setup
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.7)

sequence = []
sequence_length = 30

gesture = ""
sentence = []
last_spoken = 0

def extract_keypoints(results):
    if results.multi_hand_landmarks:
        hand = results.multi_hand_landmarks[0]
        return np.array([[lm.x, lm.y, lm.z] for lm in hand.landmark]).flatten()
    return np.zeros(63)

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    results = hands.process(image)

    keypoints = extract_keypoints(results)
    sequence.append(keypoints)
    sequence = sequence[-sequence_length:]

    if len(sequence) == sequence_length:
        input_data = np.expand_dims(sequence, axis=0)
        prediction = model.predict(input_data, verbose=0)

        new_gesture = labels[np.argmax(prediction)]

        # Speak + build sentence (with delay)
        if new_gesture != gesture and time.time() - last_spoken > 2:
            gesture = new_gesture

            if gesture not in sentence:
                sentence.append(gesture)

            speak(" ".join(sentence))
            last_spoken = time.time()

        # Show current word
        cv2.putText(frame, "Word: " + gesture, (10, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

        # Show full sentence
        cv2.putText(frame, "Sentence: " + " ".join(sentence), (10, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,255), 2)

    cv2.imshow("Sign Translator", frame)

    key = cv2.waitKey(1)

    # Press Q to quit
    if key & 0xFF == ord('q'):
        break

    # Press R to reset sentence
    if key & 0xFF == ord('r'):
        sentence = []
        gesture = ""

cap.release()
cv2.destroyAllWindows()
