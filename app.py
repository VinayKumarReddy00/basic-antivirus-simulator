from flask import Flask, render_template, request
import os
import hashlib

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Example malicious hashes
MALWARE_HASHES = {
    "e99a18c428cb38d5f260853678922e03abd8334cb0f4f4f4f4f4f4f4f4f4f4f"
}

def calculate_sha256(filepath):
    sha256 = hashlib.sha256()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(4096), b""):
            sha256.update(chunk)
    return sha256.hexdigest()

@app.route("/", methods=["GET", "POST"])
def home():
    result = None

    if request.method == "POST":
        file = request.files.get("file")

        if file and file.filename:
            filepath = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(filepath)

            file_hash = calculate_sha256(filepath)

            if file_hash in MALWARE_HASHES:
                result = f"⚠️ Threat Detected! SHA-256: {file_hash}"
            else:
                result = f"✅ File is Safe. SHA-256: {file_hash}"

    return render_template("index.html", result=result)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)