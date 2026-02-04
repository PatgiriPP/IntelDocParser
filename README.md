# 📄 Intelligent Document Parser (AI-OCR)

A professional Computer Vision pipeline that extracts structured data from unstructured documents using Deep Learning and stores them in a cloud-native database.

## 🚀 Overview
This project addresses the challenge of digitizing physical documents (like receipts, IDs, and logs) by combining **Computer Vision** with a **RESTful API** and **Cloud Storage**. It uses a ResNet+LSTM based OCR engine to handle scene-text extraction and stores the results in real-time.



## 🛠 Tech Stack
- **AI/ML:** EasyOCR (Deep Learning based: ResNet for feature extraction + LSTM for sequence labeling)
- **Backend:** Flask (Python)
- **Database:** Google Firebase Firestore
- **Image Processing:** OpenCV
- **Tools:** Postman (API Testing), Virtualenv

## ✨ Key Features
- **Deep Learning OCR:** Uses `EasyOCR` for high accuracy on noisy images compared to traditional Tesseract.
- **Multi-language Support:** Configured for both **English** and **German** document parsing.
- **Real-time Persistence:** Automatic synchronization of extracted text to a NoSQL cloud database.
- **Secure Architecture:** Implements security best practices by decoupling cloud credentials using environment protection.

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/yourusername/IntelDocParser.git](https://github.com/yourusername/IntelDocParser.git)
   cd IntelDocParser

   Set up Virtual Environment:

2. **PowerShell**
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
3. **Firebase Configuration:**

Place your serviceAccountKey.json in the root directory.

Ensure the Cloud Firestore API is enabled in your Google Cloud Console.

📖 Usage
1. **Start the Flask server:**

Bash
python app.py
2. **Send a POST request using curl or Postman:**

PowerShell
curl.exe -X POST -F "file=@path/to/your/document.jpg" "[http://127.0.0.1:5000/parse](http://127.0.0.1:5000/parse)"
📈 Future Roadmap
[ ] Add RAG (Retrieval-Augmented Generation) to allow querying documents via a chatbot.

[ ] Implement a React/Next.js Frontend for easier user uploads.

[ ] Add Preprocessing Filters (Grayscale/Deskewing) to improve accuracy on low-quality scans.