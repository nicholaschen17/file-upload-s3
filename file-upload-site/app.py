from pathlib import Path

from flask import Flask, render_template, request, redirect, session
from dotenv import load_dotenv
import boto3, os

_base = Path(__file__).resolve().parent
load_dotenv(_base.parent / ".env")
load_dotenv(_base / ".env")

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

_region = os.getenv("AWS_REGION") or None
_boto_session = boto3.Session(region_name=_region)
if _boto_session.get_credentials() is None:
    raise RuntimeError(
        "No AWS credentials found. boto3 could not sign S3 requests. Set AWS_ACCESS_KEY_ID and "
        "AWS_SECRET_ACCESS_KEY in .env (project root or next to app.py), run `aws configure`, "
        "or use another credential source boto3 recognizes."
    )
s3 = _boto_session.client("s3")
BUCKET = os.getenv("AWS_S3_BUCKET")
if not BUCKET:
    raise RuntimeError(
        "AWS_S3_BUCKET is not set. Define it in .env at the project root or next to app.py, "
        "or export it in your shell."
    )

@app.route("/")
def index():
    # List all files in S3
    objects = s3.list_objects_v2(Bucket=BUCKET, Prefix="fiction/")
    files = objects.get("Contents", [])
    return render_template("index.html", files=files)

@app.route("/download/<path:key>")
def download(key):
    # Generate a presigned URL (valid 10 min)
    url = s3.generate_presigned_url(
        "get_object",
        Params={"Bucket": BUCKET, "Key": key},
        ExpiresIn=600
    )
    return redirect(url)

@app.route("/upload", methods=["GET", "POST"])
def upload():

    if not session.get("logged_in"):
        return redirect("/login")

    if not session.get("admin"):
        return redirect("/")

    if request.method == "POST":
        file = request.files["file"]
        title = request.form["title"]
        author = request.form["author"]
        description = request.form["description"]

        s3.upload_fileobj(file, BUCKET, "fiction/" + title + " - " + author + ".pdf")
        return redirect("/")

    return render_template("upload.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST" and request.form["password"] == os.getenv("ADMIN_PASSWORD"):
        session["logged_in"] = True
        session["admin"] = True
        return redirect("/")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)