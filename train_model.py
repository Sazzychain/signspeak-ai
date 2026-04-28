import numpy as np
import os
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense

DATA_PATH = "processed"

labels = os.listdir(DATA_PATH)
label_map = {label: i for i, label in enumerate(labels)}

sequences = []
targets = []

for label in labels:
    label_path = os.path.join(DATA_PATH, label)

    if not os.path.isdir(label_path):
        continue

    for file in os.listdir(label_path):
        if file.endswith(".npy"):
            data = np.load(os.path.join(label_path, file))
            sequences.append(data)
            targets.append(label_map[label])

X = np.array(sequences)
y = np.array(targets)

print("Dataset shape:", X.shape)

model = Sequential([
    LSTM(64, return_sequences=True, input_shape=(30, 63)),
    LSTM(128, return_sequences=True),
    LSTM(64),
    Dense(64, activation='relu'),
    Dense(len(labels), activation='softmax')
])

model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

model.fit(X, y, epochs=10)

model.save("new_model.h5")

with open("labels.txt", "w") as f:
    for label in labels:
        f.write(label + "\n")
