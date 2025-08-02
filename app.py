from flask import Flask, request, render_template, send_file
import os
import uuid
import yt_dlp

app = Flask(__name__)

DOWNLOAD_FOLDER = "downloads"
os.makedirs(DOWNLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        video_url = request.form["url"]
        filename = f"{uuid.uuid4()}.mp4"
        filepath = os.path.join(DOWNLOAD_FOLDER, filename)

        ydl_opts = {
            'format': 'best[ext=mp4]',
            'outtmpl': filepath,
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([video_url])
            return send_file(filepath, as_attachment=True)
        except Exception as e:
            return f"❌ Error: {str(e)}"
        finally:
            if os.path.exists(filepath):
                os.remove(filepath)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(port=5000)
