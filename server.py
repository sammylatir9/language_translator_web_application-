from flask import Flask, render_template, request, jsonify
from engine import translate_text, text_to_speech

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/translate", methods=["POST"])
def translate():
    try:
        data = request.get_json()

        text = data.get("text")
        target_lang = data.get("target_lang")

        translated = translate_text(text, target_lang)
        audio_path = text_to_speech(translated, target_lang)

        return jsonify({
            "translation": translated,
            "audio_url": audio_path
        })

    except Exception as e:
        print("❌ ERROR:", e)

        return jsonify({
            "translation": "Error occurred",
            "audio_url": "",
            "error": str(e)
        }), 500

from flask import send_from_directory
import os

@app.route('/audio/<filename>')
def serve_audio(filename):
    return send_from_directory("audio", filename)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860)