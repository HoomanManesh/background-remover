"""
HM Background Remover — Flask Server
=====================================
This file is a thin bridge. All background removal logic lives in bg_engine.py.
Flask handles:
  - Serving the frontend (static/index.html)
  - Receiving uploaded images
  - Calling the Python engine
  - Returning the processed image
"""

import os
import uuid
from flask import Flask, request, jsonify, send_file, send_from_directory
from flask_cors import CORS
from bg_engine import remove_background

app = Flask(__name__, static_folder='static')
CORS(app)

UPLOAD_FOLDER = 'uploads'
OUTPUT_FOLDER = 'outputs'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


# ── Serve frontend ────────────────────────────────────────────────────────
@app.route('/')
def index():
    return send_from_directory('static', 'index.html')


# ── Remove background endpoint ────────────────────────────────────────────
@app.route('/api/remove-bg', methods=['POST'])
def remove_bg():
    if 'image' not in request.files:
        return jsonify({'error': 'No image uploaded.'}), 400

    file = request.files['image']

    if file.filename == '':
        return jsonify({'error': 'No file selected.'}), 400

    if not allowed_file(file.filename):
        return jsonify({'error': 'Unsupported file type. Please upload PNG, JPG, or WEBP.'}), 400

    # Save upload with unique name to avoid collisions
    ext        = file.filename.rsplit('.', 1)[1].lower()
    unique_id  = str(uuid.uuid4())
    input_path = os.path.join(UPLOAD_FOLDER, f'{unique_id}.{ext}')
    output_path = os.path.join(OUTPUT_FOLDER, f'{unique_id}_nobg.png')

    file.save(input_path)

    # Call the Python engine
    success, error = remove_background(input_path, output_path)

    # Clean up the upload
    os.remove(input_path)

    if not success:
        return jsonify({'error': error}), 500

    # Send the processed image back
    return send_file(
        output_path,
        mimetype='image/png',
        as_attachment=True,
        download_name='removed_bg.png'
    )


# ── Start ─────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    print('\n╔══════════════════════════════════════╗')
    print('║  HM Background Remover               ║')
    print('║  http://localhost:5000                ║')
    print('╚══════════════════════════════════════╝\n')
    app.run(debug=True, port=5000)