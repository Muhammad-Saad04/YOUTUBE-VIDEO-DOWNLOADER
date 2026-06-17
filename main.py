from flask import Flask, request, render_template, send_file, redirect, url_for
import yt_dlp as youtube_dl
import time
import os

app = Flask(__name__)
app.secret_key = "sjfskldfjsklfjsklf"


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/", methods=["POST"])
def download():
    try:
        link = request.form.get("input")
        type = request.form.get("type")
        video_quality = request.form.get("video-options")
        audio_ext = request.form.get("audio-options")
        
        if type == "audio":
            ydl_opt = {
                "format": (
                    f"bestaudio[ext={audio_ext}]/bestaudio[ext=m4a]/bestaudio/best"
                ),
                "outtmpl": "%(title)s.%(ext)s",  # Save the file with the title as the name
            }
        elif type == "video":
            ydl_opt = {
            "format": f"bestvideo[height<={video_quality}][ext=mp4]+bestaudio[ext=m4a]"
                    f"/best[height<={video_quality}][ext=mp4]/best[ext=mp4]",
            "outtmpl": "%(title)s.%(ext)s",  # Save the file with the title as the name
        }
        with youtube_dl.YoutubeDL(ydl_opt) as ydl:
            info_dict = ydl.extract_info(link , download=False)
            video_title = info_dict.get("title", "Unknown Title")
            print(video_title)
            ydl.download([link])
            time.sleep(4)
            if type == "video":
                video_file = f"{video_title}.mp4"
            elif type == "audio":
                video_file = f"{video_title}.{audio_ext}"
            # video_path = os.path.join(os.getcwd(), video_file)
            print("Download complete!")
            download_complete = True
        return redirect(url_for("downloadfile", video=video_file))
        # return render_template("index.html", downl_comp=download_complete, title=video_title,)
    except youtube_dl.DownloadError:
        return render_template("index.html", error="There was an error please check your URL or try again.")
    

@app.route("/download")
def downloadfile():
    p = request.args.get("video")
    return send_file(p, as_attachment=True)



if __name__ == '__main__':
    app.run(debug=True)