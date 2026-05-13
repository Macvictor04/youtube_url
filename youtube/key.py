import requests


def get_video_data(video_id):
    API_KEY = "AIzaSyD4F2F2Eh4svQX7fHJETRaHz_w1Pyg3Z7U"

    url = f"https://www.googleapis.com/youtube/v3/videos?part=snippet,statistics&id={video_id}&key={API_KEY}"
    response = requests.get(url)
    data = response.json()
    
    items = data.get('items')

    if not items:
        return None
    video = items[0]

    snippet = video['snippet']
    statistics = video['statistics']

    return {
        "title":snippet.get('title'),
        "description":snippet.get('description'),
        "channel":snippet.get('channelTitle'),
        "created_at":snippet.get('publishedAt'),
        "views":statistics.get('viewCount', 0),
        "likes":statistics.get('likeCount', 0),
        "comments":statistics.get('commentCount', 0),
    }
    