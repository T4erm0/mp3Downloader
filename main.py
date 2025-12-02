import yt_dlp

DOWNLOAD_DIR = "/Users/nagavenkataramarajuganapathi/Documents/carMusic"

videos_list = []
while True:
    url = input("Video URL (q to quit): ").strip()
    if url.lower() == "q":
        break
    if url:
        videos_list.append(url)

ydl_opts = {
    'format': 'bestaudio/best',
    'outtmpl': f'{DOWNLOAD_DIR}/%(title)s.%(ext)s',
    'postprocessors': [{
        'key': 'FFmpegExtractAudio',
        'preferredcodec': 'mp3',
        'preferredquality': '192',
    }],
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    for url in videos_list:
        ydl.download([url])
