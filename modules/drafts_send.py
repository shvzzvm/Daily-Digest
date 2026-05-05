import subprocess
import urllib.parse

def get_draft_uuid():
    with open("/Users/Knowledge./Library/Containers/com.agiletortoise.Drafts-OSX/Data/Documents/uuid.txt", "r") as f:
        return f.read().strip()

def send_to_drafts(content):
    # Encode the content to be URL-safe
    encoded = urllib.parse.quote(content)
    
    # Construct the command to send the content to Drafts
    URL = f"drafts5://x-callback-url/append?uuid={get_draft_uuid()}&text={encoded}"
    
    # Execute the command
    subprocess.run(["open", URL])
    