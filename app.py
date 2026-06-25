from flask import Flask, render_template, jsonify
import os
import shutil

app = Flask(__name__)

SOURCE_FOLDER = os.path.expanduser("~/Downloads")

FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mov"],
    "Audio": [".mp3", ".wav"]
}

def organize_files():
    results = []

    for filename in os.listdir(SOURCE_FOLDER):
        file_path = os.path.join(SOURCE_FOLDER, filename)

        if os.path.isdir(file_path):
            continue

        for folder_name, extensions in FILE_TYPES.items():
            if any(filename.lower().endswith(ext) for ext in extensions):
                target_folder = os.path.join(SOURCE_FOLDER, folder_name)
                os.makedirs(target_folder, exist_ok=True)

                shutil.move(file_path, os.path.join(target_folder, filename))
                results.append(f"{filename} → {folder_name}")
                break

    return results

@app.route("/")
def home():
    return '''
    <h1>File Organizer SaaS</h1>
    <button onclick="organize()">Organize Files</button>
    <pre id="output"></pre>

    <script>
    async function organize() {
        const res = await fetch("/organize");
        const data = await res.json();
        document.getElementById("output").innerText = data.join("\\n");
    }
    </script>
    '''

@app.route("/organize")
def run_organizer():
    return jsonify(organize_files())

if __name__ == "__main__":
    app.run(debug=True)