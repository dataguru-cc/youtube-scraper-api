"""YouTube scraper API: DataGuru Python SDK example.

Runs DataGuru's YouTube APIs and prints the JSON they return:
  - YouTube Channel Details: $0.0022 per successful request ($2.20 per 1,000)
  - YouTube Video Comments: $0.0012 per successful request ($1.20 per 1,000)
  - YouTube Video Details: $0.0022 per successful request ($2.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py youtube-channel
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def youtube_channel(dg):
    """YouTube Channel Details: Scrape YouTube channel metadata, subscriber count, total video count, description, and links."""
    return dg.call(
        "youtube-channel",
        target="@MrBeast",
    )


def youtube_comments(dg):
    """YouTube Video Comments: Extract top comments, author usernames, upvote counts, and replies from a YouTube video."""
    return dg.call(
        "youtube-comments",
        video_url="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
        limit=10,
    )


def youtube_video(dg):
    """YouTube Video Details: Extract YouTube video details, views, likes, publication date, description, and tags."""
    return dg.call(
        "youtube-video",
        target="https://www.youtube.com/watch?v=dQw4w9WgXcQ",
    )


EXAMPLES = {
    "youtube-channel": youtube_channel,
    "youtube-comments": youtube_comments,
    "youtube-video": youtube_video,
}
DEFAULT = ['youtube-channel', 'youtube-comments', 'youtube-video']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
