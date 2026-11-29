from flask import Flask, request, jsonify
from pathlib import Path
from werkzeug.utils import secure_filename

app = Flask(__name__)

UPLOAD_FOLDER = Path("uploads")
UPLOAD_FOLDER.mkdir(exist_ok=True)

ALLOWED_EXTENSIONS = {".wav", ".mp3", ".m4a", ".ogg"}

@app.route("/")
def home():
    return "Felix Music AI Voice Server is running"

@app.route("/upload-voice", methods=["POST"])
def upload_voice():
    if "audio" not in request.files:
        return jsonify({"error": "No audio file provided"}), 400

    audio = request.files["audio"]

    if not audio.filename:
        return jsonify({"error": "No filename"}), 400

    extension = Path(audio.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        return jsonify({"error": "Unsupported audio format"}), 400

    filename = secure_filename(audio.filename)
    save_path = UPLOAD_FOLDER / filename
    audio.save(save_path)

    return jsonify({
        "message": "Voice recording received",
        "filename": filename
    }), 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=7860)
