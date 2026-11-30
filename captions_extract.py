import yt_dlp
import os

# currently I am extracting captions in preperations to train a machine learning model to read captions
# unfortunately there is no way for me to automate this process without instaloader, however instaloader is buggy and risk my personal account banned
# so I will manually insert links to ~50 reels 
url = "https://www.instagram.com/p/DN3Q7Io2g9D/"

ydl_opts = {
    "skip_download": True,
    "quiet": True,
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(url, download=False)
    video_id = info.get("id", "reel_caption")
    caption = info.get("description", "")

folder = "Captions"
folder_path = os.path.join(folder, f"{video_id}.txt")

with open(folder_path, "x", encoding="utf-8") as f:
    f.write(caption)
