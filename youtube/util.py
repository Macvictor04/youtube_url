import re

def extract_video_id(url):
    pattern = r"(?:v=|youtu\.be/|shorts/|embed/)([^&?/]+)"
    match = re.search(pattern, url)

    if match:
          video_id = match.group(1)
    else:
          video_id = url

    if re.match(r"^[a-zA-Z0-9_-]{11}$", video_id):
          return video_id
    
    return None


