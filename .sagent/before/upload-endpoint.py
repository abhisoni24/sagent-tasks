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
