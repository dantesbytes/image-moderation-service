from flask import Flask, request, jsonify
from nudenet import NudeDetector
from deepface import DeepFace
import tempfile
import os

app = Flask(__name__)

nude_detector = NudeDetector()

@app.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("file")
    if not file:
        return jsonify({"allowed": False, "reason": "No file uploaded"}), 400

    # Save temp file
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    file.save(temp_file.name)

    # 1️⃣ Check nudity
    nude_result = nude_detector.classify(temp_file.name)
    for res in nude_result.values():
        if res.get("unsafe") > 0.6:  # threshold 60%
            os.unlink(temp_file.name)
            return jsonify({"allowed": False, "reason": "Image contains nudity"})

    # 2️⃣ Check age
    try:
        face_results = DeepFace.analyze(temp_file.name, actions=["age"])
        age = face_results["age"]
        if age < 18:
            os.unlink(temp_file.name)
            return jsonify({"allowed": False, "reason": "Person appears under 18"})
    except Exception as e:
        # No face detected, ignore age check
        pass

    os.unlink(temp_file.name)
    return jsonify({"allowed": True})

if __name__ == "__main__":
    app.run(debug=True)
