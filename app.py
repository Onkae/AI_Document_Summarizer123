from flask import Flask,request,jsonify,send_file
import os
from utils.file_parser import extract_text
from utils.summarizer import summarize_text

app=Flask(__name__)

UPLOAD_FOLDER="uploads"
os.makedirs(UPLOAD_FOLDER,exist_ok=True)
app.config['UPLOAD_FOLDER']=UPLOAD_FOLDER


@app.route('/')
def home():
    return "AI Document Summarizer Backend Running"


@app.route('/upload', methods=['POST'])
def upload_file():
        if 'file' not in request.files:
              return jsonify({'error': 'No file uploaded'}), 400
        file = request.files['file']
        if file.filename == '':
                return jsonify({'error': 'No file selected'}), 400


        
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        file.save(file_path)

        # Extract text
        text = extract_text(file_path)

         # Summarize text
        summary = summarize_text(text)

          # Return summary
        return jsonify({'filename': file.filename, 'summary': summary})

# Download summary route
@app.route('/download/<filename>', methods=['GET'])
def download_summary(filename):
    summary_file_path = os.path.join(app.config['SUMMARY_FOLDER'], f"summary_{filename}.txt")
    if os.path.exists(summary_file_path):
        return send_file(summary_file_path, as_attachment=True)
    else:
        return jsonify({'error': 'File not found'}), 404

if __name__ == "__main__":
    app.run(debug=True)