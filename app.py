import os
import tempfile
import shutil
from urllib.parse import urlparse

from flask import Flask, jsonify, render_template, request, send_file, after_this_request
import yt_dlp

app = Flask(__name__)
ALLOWED_HOSTS = {
    "facebook.com", "www.facebook.com", "m.facebook.com", "fb.watch",
    "tiktok.com", "www.tiktok.com", "vm.tiktok.com", "vt.tiktok.com"
}

def allowed_video_url(value):
    try:
        parsed = urlparse(value.strip())
        host = (parsed.hostname or "").lower()
        return parsed.scheme == "https" and (
            host in ALLOWED_HOSTS or
            any(host.endswith("." + domain) for domain in ("facebook.com", "tiktok.com"))
        )
    except Exception:
        return False

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/robots.txt")
def robots():
    return "User-agent: *\\nAllow: /\\n", 200, {"Content-Type": "text/plain"}

@app.get("/health")
def health():
    return jsonify(status="ok")

@app.post("/api/download")
def download():
    data = request.get_json(silent=True) or {}
    url = (data.get("url") or "").strip()
    if not allowed_video_url(url):
        return jsonify(error="Masukkan URL HTTPS Facebook atau TikTok yang valid."), 400

    temp_dir = tempfile.mkdtemp(prefix="clipchied_")
    output_template = os.path.join(temp_dir, "%(title).80s-%(id)s.%(ext)s")
    options = {
        "outtmpl": output_template,
        "format": "best[ext=mp4]/best",
        "noplaylist": True,
        "quiet": True,
        "no_warnings": True,
        "restrictfilenames": True,
        "max_filesize": 500 * 1024 * 1024,
        "socket_timeout": 25,
    }
    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            info = ydl.extract_info(url, download=True)
            filepath = ydl.prepare_filename(info)
            if not os.path.isfile(filepath):
                candidates = [
                    os.path.join(temp_dir, name)
                    for name in os.listdir(temp_dir)
                    if os.path.isfile(os.path.join(temp_dir, name))
                ]
                if not candidates:
                    raise RuntimeError("File hasil unduhan tidak ditemukan.")
                filepath = candidates[0]

        @after_this_request
        def cleanup(response):
            shutil.rmtree(temp_dir, ignore_errors=True)
            return response

        return send_file(filepath, as_attachment=True, download_name=os.path.basename(filepath))
    except Exception:
        shutil.rmtree(temp_dir, ignore_errors=True)
        return jsonify(error="Video tidak dapat diproses. Pastikan tautan publik dan Anda memiliki izin untuk mengunduhnya."), 422

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")), debug=False)
