# SignSpeak AI 🧠✋🔊

**Real-Time Sign Language to Speech Translator using AI**

---

##  Overview

**SignSpeak AI** is a real-time accessibility tool that translates sign language gestures into spoken words using computer vision and AI voice synthesis.

It enables seamless communication between **deaf or non-verbal individuals** and **non-signers**, bridging a critical communication gap through AI.

---

##  Problem

Millions of people rely on sign language to communicate, but most of the world does not understand it. This creates barriers in everyday interactions.

---

## 💡 Solution

SignSpeak AI captures hand gestures through a webcam, interprets them using a trained deep learning model, builds sentences, and converts them into **natural speech using ElevenLabs AI**.

---

## ✨ Features

* ✋ Real-time hand gesture detection (MediaPipe)
* 🧠 Deep learning gesture recognition (LSTM model)
* 📝 Dynamic sentence construction
* 🔊 Natural voice output using ElevenLabs API
* 🎥 Live webcam interaction
* 🎮 Controls for reset and interaction

---

## 🧠 Spec-Driven Development (Kiro Approach)

This project follows a **spec-driven development methodology inspired by Kiro**.

Instead of jumping straight into coding, we first defined:

* System objectives
* Inputs and outputs
* Core modules
* Constraints and behavior

### 📄 Specification Summary

| Component        | Description                               |
| ---------------- | ----------------------------------------- |
| Vision Module    | Extracts hand landmarks using MediaPipe   |
| ML Model         | Predicts gestures using LSTM              |
| Sentence Builder | Combines gestures into meaningful phrases |
| Voice Module     | Converts text to speech via ElevenLabs    |

This structured approach ensured:

* Clear architecture
* Faster development
* Maintainable code

---

## 🔊 Voice AI Integration

We use **ElevenLabs** to convert generated sentences into natural speech in real time.

### Voice Features:

* Low-latency text-to-speech
* Adjustable voice parameters (stability, similarity)
* Realistic, human-like output

This transforms the system from a visual tool into a **fully interactive communication assistant**.

---

## 🛠️ Tech Stack

* Python
* TensorFlow / Keras
* OpenCV
* MediaPipe
* ElevenLabs API

---

## ⚙️ How It Works

1. Webcam captures hand gestures
2. MediaPipe extracts hand landmarks
3. LSTM model predicts gesture
4. Gestures are combined into a sentence
5. ElevenLabs converts sentence → speech
6. Audio is played instantly

---

## 📦 Installation

```bash
git clone https://github.com/YOUR_USERNAME/signspeak-ai.git
cd signspeak-ai
pip install -r requirements.txt
```

---

## ▶️ Run the App

```bash
python vision.py
```

---

## 🎮 Controls

| Key | Action         |
| --- | -------------- |
| Q   | Quit           |
| R   | Reset sentence |

---

## 🔊 Example

Gesture sequence:

HELLO → HOW → ARE → YOU

Output:

"Hello, how are you?"

---

## 🌍 Impact

SignSpeak AI improves accessibility by enabling real-time communication for the deaf and non-verbal community.

It demonstrates how AI can be used not just for automation—but for **inclusion**.

---

## 📹 Demo Video

👉 (Add your demo video link here)

---

## 🧪 Future Improvements

* 🌐 Multi-language support
* 😊 Emotion-aware voice tone
* 🤖 AI conversational replies
* 📱 Mobile/web deployment

---

## 🏁 Hackathon Submission

This project was built for a hackathon using:

* Spec-driven development (Kiro-inspired workflow)
* ElevenLabs voice AI

---

## 📣 Tags

#ElevenHacks #CodeWithKiro

---

## 👨‍💻 Author

Your Name
GitHub: https://github.com/YOUR_USERNAME
