# from flask import Flask, request, render_template
# import yt_dlp as youtube_dl

# app = Flask(__name__)
# app.secret_key = "sjfskldfjsklfjsklf"


# @app.route("/")
# def home():
#     return render_template("index.html")


# @app.route("/", methods=["POST"])
# def download():
#     link = request.form.get("input")
#     quality_opt = request.form.get("options")
#     print(quality_opt)
#     ydl_opt = {
#         "format": f"bestvideo[height<={quality_opt}][ext=mp4]+bestaudio[ext=m4a]"
#                   f"/best[height<={quality_opt}][ext=mp4]/best[ext=mp4]",
#     }
#     with youtube_dl.YoutubeDL(ydl_opt) as ydl:
#         ydl.download([link])
#         print("Download complete!")
#         return "Your Download is Completed!"


# if __name__ == '__main__':
    # app.run(debug=True)
#     from flask import Flask, request, render_template, send_file
# import yt_dlp as youtube_dl
# import time
# import os

# app = Flask(__name__)
# app.secret_key = "sjfskldfjsklfjsklf"


# @app.route("/")
# def home():
#     return render_template("index.html")


# @app.route("/", methods=["POST"])
# def download():
#     try:
#         link = request.form.get("input")
#         type = request.form.get("type")
#         video_quality = request.form.get("video-options")
#         audio_ext = request.form.get("audio-options")
        
#         if type == "audio":
#             ydl_opt = {
#                 "format": (
#                     f"bestaudio[ext={audio_ext}]/bestaudio[ext=m4a]/bestaudio/best"
#                 ),
#             }
#         elif type == "video":
#             ydl_opt = {
#             "format": f"bestvideo[height<={video_quality}][ext=mp4]+bestaudio[ext=m4a]"
#                     f"/best[height<={video_quality}][ext=mp4]/best[ext=mp4]",
#         }
#         with youtube_dl.YoutubeDL(ydl_opt) as ydl:
#             info_dict = ydl.extract_info(link , download=False)
#             video_title = info_dict.get("title", "Unknown Title")
#             formats = info_dict.get("formats", [])
#             if formats:
#                 # Filter formats based on the user's selection
#                 for fmt in formats:
#                     if fmt['format_note'] == f'{video_quality}' and fmt["ext"] == "mp4":
#                         download_url = fmt.get("url")
#                         break
#                 else:
#                     download_url = formats[0].get("url", None)

#                 if download_url:
#                     return render_template("index.html", downl_comp=True, title=video_title, file_url=download_url)
                
#             return render_template("index.html", error="Unable to find the download link")

#             # ydl.download([link])
#             # time.sleep(4)
#             # print("Download complete!")
            
           
#             #Check if the file already exists then send it back
#             # file_path = f"./{video_title}"
#             # print(file_path)
#             # if os.path.isfile(file_path):
                
#             #      return render_template("index.html", already_downloaded=True, title=video_title, file_path=file_path)
#              #If the file does not exist then download the video.
#             # else:
                
#             #     return render_template("index.html", downl_comp=download_complete, title=video_title)
        
#     except youtube_dl.DownloadError:
#         return render_template("index.html", error="There was an error please check your URL or try again.")



# if __name__ == '__main__':
#     app.run(debug=True)
