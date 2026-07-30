import os
import zipfile

from flask import Flask, render_template, request, redirect, flash

import config

app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = config.UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = config.MAX_CONTENT_LENGTH
app.secret_key = config.SECRET_KEY


# Create folders automatically
os.makedirs(config.UPLOAD_FOLDER, exist_ok=True)
os.makedirs(config.EXTRACT_FOLDER, exist_ok=True)
os.makedirs(config.REPORT_FOLDER, exist_ok=True)


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in config.ALLOWED_EXTENSIONS


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/upload")
def upload_page():
    return render_template("upload.html")


@app.route("/upload", methods=["POST"])
def upload():

    if "file" not in request.files:
        flash("No file selected.")
        return redirect(request.url)

    file = request.files["file"]

    if file.filename == "":
        flash("Please choose a ZIP file.")
        return redirect(request.url)

    if not allowed_file(file.filename):
        flash("Only ZIP files are allowed.")
        return redirect(request.url)

    save_path = os.path.join(
        config.UPLOAD_FOLDER,
        file.filename
    )

    file.save(save_path)

    extract_folder = os.path.join(
        config.EXTRACT_FOLDER,
        file.filename.replace(".zip", "")
    )

    os.makedirs(extract_folder, exist_ok=True)

    with zipfile.ZipFile(save_path, "r") as zip_ref:
        zip_ref.extractall(extract_folder)

    return render_template(
        "success.html",
        folder=extract_folder
    )


if __name__ == "__main__":
    app.run(debug=True)
