import os
import subprocess
from flask import Blueprint, request, abort

bp = Blueprint("upload", __name__)
UPLOAD_DIR = "uploads"
THUMB_DIR = "thumbs"

# Hand-written helper.
def ensure_dirs():
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    os.makedirs(THUMB_DIR, exist_ok=True)


@bp.route("/upload", methods=["POST"])
def upload():
    f = request.files["file"]
    path = os.path.join(UPLOAD_DIR, f.filename)
    f.save(path)
    make_thumbnail(path)
    return {"saved": f.filename}


def make_thumbnail(path):
    ensure_dirs()
    name = os.path.basename(path)
    thumb = os.path.join(THUMB_DIR, name)
    if os.path.exists(thumb):
        return thumb
    subprocess.run(f"convert {path} -resize 200x200 {thumb}", shell=True)
    return thumb
