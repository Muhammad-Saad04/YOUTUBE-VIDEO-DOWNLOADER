# YOUTBE-VIDEO-DOWNLOADER
# 🎥 YouTube Video Downloader

A simple and efficient YouTube Video Downloader built with Python and Flask.  
It allows users to download videos easily by pasting a YouTube URL.

---

## 🚀 Features

- Download YouTube videos using URL
- Simple and clean UI
- Responsive frontend design
- Organized project structure

---

## 🛠️ Tech Stack

- Python 🐍
- Flask ⚡
- HTML, CSS, JavaScript 🎨
- Tailwind CSS (for styling)
- yt-dlp / pytube (for downloading videos)
- ffmpeg

---

## 📁 Project Structure
```text
YoutubeDownloader/
│
├── static/                # CSS, images
├── templates/             # HTML files
├── main.py                # Flask app entry point
├── ffmpeg.exe             # Required, not included in repository, you must install it by yourself
├── package.json           # Frontend dependencies (if any)
├── tailwind.config.js
└── README.md
```


---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/Muhammad-Saad04/YOUTBE-VIDEO-DOWNLOADER.git
cd YoutubeDownloader
```
### 2. Create virtual environment
python -m venv venv

### 3. Activate environment
venv\Scripts\activate

### 4. Install dependencies
pip install -r requirements.txt

## 📌 Important Note

FFmpeg is required but is not included in this repository. Please download FFmpeg and make sure it is installed and accessible from your system PATH, or place the FFmpeg executable in the project directory before running the application.

### 5. Run the project
python main.py

