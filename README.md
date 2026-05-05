# YT Download - YouTube to MP3

Simple script to download YouTube videos as MP3 (320kbps).

## Requirements

- Python 3.8+
- FFmpeg

## Installation

### 1. Install FFmpeg

```bash
winget install Gyan.FFmpeg
```

After installing, **restart your terminal** so the PATH updates.

To verify it installed correctly:

```bash
ffmpeg -version
```

### 2. Install Python dependencies

```bash
pip install yt-dlp
```

> If you skip this step, the script will install it automatically on first run.

## Usage

### With argument

```bash
python ytdownload.py https://www.youtube.com/watch?v=VIDEO_ID
```

### Without argument (interactive mode)

```bash
python ytdownload.py
```

It will prompt you for the link.

## Output

MP3 files are saved to the `./downloads/` folder, named after the video title.
"# youtube-music-downloader" 
