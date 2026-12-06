# Video Downloader using python programming language

import yt_dlp

print("Welcome to Video Downloader!")

url = input("Enter YouTube video URL: ")

options = {
    'format': 'best',
    'outtmpl': '%(title)s.%(ext)s'
}

try:
    with yt_dlp.YoutubeDL(options) as downloader:
        downloader.download([url])

    print("\nVideo downloaded successfully!")

except Exception as e:
    print("Download failed:", e)
