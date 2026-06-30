from flask import Flask, render_template, request, redirect, send_file
import boto3
import os

app = Flask(__name__)

BUCKET_NAME = "cloud-storage-demo-767828728771-ap-south-1-an"

s3 = boto3.client("s3")

UPLOAD_FOLDER = "uploads"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def index():
    response = s3.list_objects_v2(Bucket=BUCKET_NAME)

    files = []

    if "Contents" in response:
        files = [obj["Key"] for obj in response["Contents"]]

    return render_template("index.html", files=files)


@app.route("/upload", methods=["POST"])
def upload():

    file = request.files["file"]

    if file.filename != "":
        s3.upload_fileobj(file, BUCKET_NAME, file.filename)

    return redirect("/")


@app.route("/download/<filename>")
def download(filename):

    path = os.path.join(UPLOAD_FOLDER, filename)

    s3.download_file(BUCKET_NAME, filename, path)

    return send_file(path, as_attachment=True)


@app.route("/delete/<filename>")
def delete(filename):

    s3.delete_object(
        Bucket=BUCKET_NAME,
        Key=filename
    )

    return redirect("/")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
