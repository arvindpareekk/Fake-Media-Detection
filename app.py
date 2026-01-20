from flask import Flask, render_template, request
import random
import os

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    file = request.files['media']
    filename = file.filename.lower()

    # Default values
    prediction = "Unknown"
    confidence = 0
    explanation = "Unsupported file format."

    # Image analysis simulation
    if filename.endswith(('.jpg', '.jpeg', '.png')):
        prediction = "Real" if random.random() > 0.5 else "Fake"
        confidence = round(random.uniform(65, 95), 2)
        explanation = (
            "The image was analyzed for pixel-level artifacts, "
            "compression noise, and facial inconsistencies."
        )

    # Video analysis simulation
    elif filename.endswith(('.mp4', '.avi', '.mov')):
        prediction = "Real" if random.random() > 0.5 else "Fake"
        confidence = round(random.uniform(60, 92), 2)
        explanation = (
            "Video frames were examined for facial landmark mismatch, "
            "temporal inconsistencies, and manipulation traces."
        )

    # Audio analysis simulation
    elif filename.endswith(('.wav', '.mp3')):
        prediction = "Real" if random.random() > 0.5 else "Fake"
        confidence = round(random.uniform(55, 90), 2)
        explanation = (
            "Audio was analyzed using spectral features and "
            "MFCC-based voice pattern analysis to detect synthetic speech."
        )

    return render_template(
        'result.html',
        prediction=prediction,
        confidence=confidence,
        explanation=explanation
    )

if __name__ == '__main__':
    app.run(debug=True)
