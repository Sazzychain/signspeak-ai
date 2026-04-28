import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("ELEVEN_API_KEY")

# ⚠️ REPLACE THIS WITH YOUR OWN VOICE ID
VOICE_ID = "your_voice_id_here"

def speak(text):
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"

    headers = {
        "xi-api-key": API_KEY,
        "Content-Type": "application/json"
    }

    data = {
        "text": text,
        "model_id": "eleven_v3"
    }

    response = requests.post(url, json=data, headers=headers)

    if response.status_code == 200:
        with open("output.mp3", "wb") as f:
            f.write(response.content)

        os.system("start output.mp3")
    else:
        print("❌ ElevenLabs Error:")
        print(response.text)
