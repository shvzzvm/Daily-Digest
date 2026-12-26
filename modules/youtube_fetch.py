# Lists new videos from the channels in youtube_channels.txt.
# Every YouTube channel has a public RSS feed, so no API key is needed. RSS is XML instead of JSON,
# so we read it with ElementTree instead of response.json().

import requests
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path

FEED_URL = "https://www.youtube.com/feeds/videos.xml"
CHANNELS_FILE = Path(__file__).resolve().parent.parent / "youtube_channels.txt"
HOURS_BACK = 24     # the digest runs once a day, so look back one day

# XML tags belong to "namespaces". This nickname lets us write "atom:title" instead of the full address.
NS = {"atom": "http://www.w3.org/2005/Atom"}


def load_channels():
    # One channel ID per line. Anything after a # is a note for humans.
    if not CHANNELS_FILE.exists():
        return []
    channels = []
    for line in CHANNELS_FILE.read_text(encoding="utf-8").splitlines():
        channel_id = line.split("#")[0].strip()
        if channel_id:
            channels.append(channel_id)
    return channels


def fetch_new_videos(channel_id, cutoff):
    response = requests.get(FEED_URL, params={"channel_id": channel_id}, timeout=15)
    response.raise_for_status()
    feed = ET.fromstring(response.content)
    channel_name = feed.findtext("atom:title", namespaces=NS)

    videos = []
    for entry in feed.findall("atom:entry", NS):
        published = datetime.fromisoformat(entry.findtext("atom:published", namespaces=NS))
        if published >= cutoff:
            videos.append({
                "channel": channel_name,
                "title": entry.findtext("atom:title", namespaces=NS),
                "url": entry.find("atom:link", NS).get("href"),
                "published": published,
            })
    return videos


def get_youtube_update():
    channels = load_channels()
    if not channels:
        print("YouTube skipped: add channel IDs to youtube_channels.txt")
        return None

    cutoff = datetime.now(timezone.utc) - timedelta(hours=HOURS_BACK)
    videos = []
    failed = []
    for channel_id in channels:
        try:
            videos += fetch_new_videos(channel_id, cutoff)
        except (requests.RequestException, ET.ParseError) as error:     # one bad channel shouldn't hide the others
            print(f"YouTube channel {channel_id} failed: {error}")
            failed.append(channel_id)

    videos.sort(key=lambda video: video["published"], reverse=True)     # newest first
    lines = [f"- {video['channel']}: [{video['title']}]({video['url']})" for video in videos]
    if failed:
        lines.append(f"⚠️ Couldn't load {len(failed)} of {len(channels)} channels")

    if not lines:
        return None
    return "\n".join(lines)


if __name__ == "__main__":
    print(get_youtube_update())
