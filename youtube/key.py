import requests
import re
from config import API_KEY

def match_key(duration_str):
    pattern = r'PT(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?'
    match =re.match(pattern, duration_str)
    hours = 0
    minutes = 0
    seconds = 0

    if not match:
        return 0
    if match.group(1):
      hours = int(match.group(1))
    if match.group(2):
        minutes = int(match.group(2))
    if match.group(3):
        seconds = int(match.group(3))
    
    total_time = (hours * 3600) + (minutes * 60) + seconds

    return total_time


def get_video_data(video_id):
    

    url = f"https://www.googleapis.com/youtube/v3/videos?part=snippet,statistics,contentDetails&id={video_id}&key={API_KEY}"
    response = requests.get(url)
    data = response.json()
    
    items = data.get('items')

    if not items:
        return None
    video = items[0]

    snippet = video['snippet']
    statistics = video['statistics']
    content_details = video['contentDetails']
    raw_duration = content_details['duration']
    cleaned_time = match_key(raw_duration)

    return {
        "title":snippet.get('title'),
        "description":snippet.get('description'),
        "channel":snippet.get('channelTitle'),
        "created_at":snippet.get('publishedAt'),
        "views":statistics.get('viewCount', 0),
        "likes":statistics.get('likeCount', 0),
        "comments":statistics.get('commentCount', 0),
        "duration_second":cleaned_time,
    }
    