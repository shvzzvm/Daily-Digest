import subprocess
import urllib.parse

def send_to_drafts(content):
    # Encode the content to be URL-safe
    encoded = urllib.parse.quote(content)
    
    # Construct the command to send the content to Drafts
    URL = f"drafts5://x-callback-url/create?text={encoded}"
    
    # Execute the command
    subprocess.run(["open", URL])
    