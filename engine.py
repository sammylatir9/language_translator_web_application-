import requests
from gtts import gTTS
import uuid
import os

# 🔑 Your Hugging Face token
API_TOKEN = ""

headers = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json"
}


# 🌍 Model mapping
MODEL_MAP = {
    "fr": "Helsinki-NLP/opus-mt-en-fr",
    "es": "Helsinki-NLP/opus-mt-en-es",
    "de": "Helsinki-NLP/opus-mt-en-de"
}


def translate_text(text, target_lang):
    print(f"🔍 Translating: {text} → {target_lang}")

    model_id = MODEL_MAP.get(target_lang, "Helsinki-NLP/opus-mt-en-fr")
    api_url = f"https://router.huggingface.co/hf-inference/models/{model_id}"

    payload = {"inputs": text}

    try:
        response = requests.post(
            api_url,
            headers=headers,
            json=payload,
            timeout=15
        )

        print("📡 Status Code:", response.status_code)
        print("📡 Raw Response:", response.text)

        # ❌ API error
        if response.status_code != 200:
            return f"API Error ({response.status_code})"

        # ✅ Safe JSON parsing
        try:
            result = response.json()
        except Exception:
            return "Invalid response from translation service"

        # ✅ Handle expected output
        if isinstance(result, list) and "translation_text" in result[0]:
            return result[0]["translation_text"]

        # ⚠️ Unexpected format
        return "Unexpected translation format"

    except requests.exceptions.Timeout:
        return "Request timed out. Try again."

    except requests.exceptions.ConnectionError:
        return "Network error. Check your internet connection."

    except Exception as e:
        print("❌ Unexpected Error:", e)
        return "Translation failed"


def text_to_speech(text, lang):
    try:
        # Ensure audio folder exists
        if not os.path.exists("audio"):
            os.makedirs("audio")

        filename = f"audio/{uuid.uuid4()}.mp3"

        tts = gTTS(text=text, lang=lang)
        tts.save(filename)

        return f"/audio/{os.path.basename(filename)}"

    except Exception as e:
        print("❌ TTS Error:", e)
        return ""