import sys
import os

try:
    import yt_dlp
except ImportError:
    print("yt-dlp not installed. Installing...")
    os.system(f"{sys.executable} -m pip install yt-dlp")
    import yt_dlp


def download_mp3(url, output_dir="./downloads"):
    os.makedirs(output_dir, exist_ok=True)

    opts = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(output_dir, "%(title)s.%(ext)s"),
        "postprocessors": [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "320",
        }],
        "quiet": False,
        "no_warnings": False,
    }

    with yt_dlp.YoutubeDL(opts) as ydl:
        print(f"\nDownloading: {url}")
        ydl.download([url])
        print("Done!\n")


if __name__ == "__main__":
    if len(sys.argv) > 1:
        link = sys.argv[1]
    else:
        link = input("YouTube URL: ").strip()

    if not link:
        print("No URL provided.")
        sys.exit(1)

    download_mp3(link)
