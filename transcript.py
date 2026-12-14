from youtube_transcript_api import YouTubeTranscriptApi
from urllib.parse import urlparse, parse_qs
import re


def get_video_id(url):
    parsed = urlparse(url)

    if parsed.hostname == "youtu.be":
        return parsed.path.strip("/").split("/")[0]

    if parsed.hostname in (
        "www.youtube.com",
        "youtube.com",
        "m.youtube.com"
    ):
        if parsed.path == "/watch":
            return parse_qs(parsed.query).get("v", [None])[0]

        if parsed.path.startswith(("/shorts/", "/embed/")):
            return parsed.path.split("/")[2]

    raise ValueError("Invalid YouTube URL")


def get_transcript(url):
    video_id = get_video_id(url)

    api = YouTubeTranscriptApi()

    transcript = api.fetch(
        video_id,
        languages=["en", "hi"]
    )

    text = " ".join(item.text for item in transcript)

    text = re.sub(r"\s+", " ", text).strip()

    return text
