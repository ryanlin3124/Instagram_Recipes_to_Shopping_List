import yt_dlp

# test url
url = "https://www.instagram.com/reel/DfAc5Dhxlu-/?utm_source=ig_web_copy_link&knvt=MzRlODBiNWFlZA==&avpt=MzRlODBiNWFlZA=="

ydl_opts = {
    "skip_download": True,
    "quiet": True,
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    info = ydl.extract_info(url, download=False)
    caption = info.get("description", "")


