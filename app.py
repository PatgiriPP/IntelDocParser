import os
import easyocr
import firebase_admin
from flask import Flask, request, jsonify
from firebase_admin import credentials, firestore
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads'

# 1. Initialize Firebase (Ensure the .json file is in this folder!)
if not firebase_admin._apps:
    cred = credentials.Certificate("serviceAccountKey.json")
    firebase_admin.initialize_app(cred)
db = firestore.client()

# 2. Initialize EasyOCR
reader = easyocr.Reader(['en', 'de'])

# ADD THIS: A simple home route to test the connection
@app.route('/')
def home():
    return "The OCR Server is Running! Use the /parse endpoint to upload files."

@app.route('/parse', methods=['POST'])
def parse_document():
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400
    
    file = request.files['file']
    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(filepath)

    try:
        result = reader.readtext(filepath, detail=0)
        extracted_text = " ".join(result)

        db.collection("documents").add({
            "filename": filename,
            "raw_text": extracted_text,
            "timestamp": firestore.SERVER_TIMESTAMP
        })

        return jsonify({"status": "Success", "text": extracted_text}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    if not os.path.exists('uploads'): os.makedirs('uploads')
    app.run(host='127.0.0.1', port=5000, debug=True)