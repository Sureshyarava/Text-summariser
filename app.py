from flask import Flask, request, jsonify
import openai
import os
import json
from dotenv import load_dotenv

app = Flask(__name__)

# Load environment variables from .env file
load_dotenv()

# Set your OpenAI API key from environment variable
openai.api_key = os.getenv("OPENAI_API_KEY")

ALLOWED_EXTENSIONS = {"txt", "json"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text(file, ext):
    if ext == "txt":
        return file.read().decode("utf-8")
    elif ext == "json":
        data = json.load(file)
        # Try to extract a 'text' field, fallback to stringifying the JSON
        return data.get("text") or json.dumps(data)
    return None

@app.route("/summarize", methods=["POST"])
def summarize():
    if "file" not in request.files:
        return jsonify({"error": "No file part"}), 400
    file = request.files["file"]
    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400
    if not allowed_file(file.filename):
        return jsonify({"error": "File type not allowed. Only .txt and .json supported."}), 400
    ext = file.filename.rsplit(".", 1)[1].lower()
    try:
        text = extract_text(file, ext)
        if not text:
            return jsonify({"error": "No text found in file."}), 400
    except Exception as e:
        return jsonify({"error": f"Failed to read file: {str(e)}"}), 400
    try:
        response = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that summarizes text."},
                {"role": "user", "content": f"Summarize the following text:\n{text}"}
            ],
            max_tokens=150
        )
        summary = response.choices[0].message.content.strip()
        return jsonify({"summary": summary})
    except Exception as e:
        return jsonify({"error": f"OpenAI API error: {str(e)}"}), 500

if __name__ == "__main__":
    app.run(debug=True)
