# Entry point. Every module follows the same rule: return a string if there is news, or None if there isn't.
# So main.py never needs to know which sport is in season.

from pathlib import Path
from dotenv import load_dotenv

from modules.Cardinals_fetch import get_STL_Cardinals_update
from modules.Blues_fetch import get_Blues_update
from modules.Arsenal_fetch import get_Arsenal_update
from modules.youtube_fetch import get_youtube_update
#from modules.news_fetch import
#from modules.verse_fetch import
from modules.drafts_send import send_to_drafts

# Heading -> function, in the order they appear in the note. To add a module, import it and add one line here.
MODULES = {
    "⚾️ Cardinals": get_STL_Cardinals_update,
    "🏒 Blues": get_Blues_update,
    "⚽️ Arsenal": get_Arsenal_update,
    "📺 YouTube": get_youtube_update,
}


def build_digest():
    sections = []
    for heading, get_update in MODULES.items():
        try:
            update = get_update()
        except Exception as error:      # if one site is down, the rest of the digest still goes out
            print(f"{heading} failed: {error!r}")
            update = "⚠️ Couldn't load this today."
        if update:                      # None means nothing to report, so skip it
            sections.append(f"## {heading}\n{update}")
    return "\n\n".join(sections)


if __name__ == "__main__":
    load_dotenv(Path(__file__).resolve().parent / ".env")   # full path, so it also works from cron
    digest = build_digest()
    print(digest)
    if digest:
        send_to_drafts(digest)
